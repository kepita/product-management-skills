#!/usr/bin/env python3
"""Read-only access to Jira and Confluence through their web (REST) APIs.

Shared by the skills in this library: the source lives in shared/scripts/ and is
copied into each skill that declares it (tools/pmskills.py sync). Standard library
only. It only ever sends GET requests: it cannot create or change anything.

Commands
  check                       Confirm the configuration and show who you are connected as.
  jira-fields                 List Jira field IDs and names (to find sprint and story-point fields).
  jira-search --jql JQL       Search issues. Output: CSV with the same columns as a Jira CSV export
                              (or --format json).
  confluence-page ID_OR_URL   Read one page as plain text with headings, lists and tables.
  confluence-search --cql CQL List matching pages (id, title, last modified, link).

Configuration (environment variables; never pass tokens on the command line)
  Atlassian Cloud:
    ATLASSIAN_SITE        e.g. https://your-company.atlassian.net
    ATLASSIAN_EMAIL       the account's email address
    ATLASSIAN_API_TOKEN   API token from id.atlassian.com > Security > API tokens
  Server or Data Center:
    JIRA_URL, CONFLUENCE_URL   base URLs, e.g. https://jira.your-company.com
    ATLASSIAN_PAT              personal access token
  Optional:
    JIRA_URL / CONFLUENCE_URL  override the Cloud URLs derived from ATLASSIAN_SITE
    JIRA_SPRINT_FIELD          default customfield_10020
    JIRA_POINTS_FIELD          default customfield_10016

Exit codes: 0 ok · 2 not configured (use the next route: browser, export or paste) ·
3 request failed (message explains why) · 4 bad arguments.
"""
from __future__ import annotations

import argparse
import base64
import csv
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

EXPORT_COLUMNS = [
    "Issue key", "Issue Type", "Summary", "Status", "Priority", "Assignee", "Reporter",
    "Created", "Updated", "Resolved", "Sprint", "Story Points", "Epic Link", "Labels",
    "Fix Version/s", "Description",
]
DEFAULT_SPRINT_FIELD = "customfield_10020"
DEFAULT_POINTS_FIELD = "customfield_10016"
TIMEOUT_SECONDS = 30
EXIT_NOT_CONFIGURED, EXIT_REQUEST_FAILED, EXIT_BAD_ARGS = 2, 3, 4


class NotConfigured(Exception):
    """Raised when the environment has no usable Jira or Confluence credentials."""


class RequestFailed(Exception):
    """Raised when an API request fails; the message never contains credentials."""


# --------------------------------------------------------------------------- configuration

class Config:
    def __init__(self, env: dict | None = None):
        env = os.environ if env is None else env
        site = env.get("ATLASSIAN_SITE", "").rstrip("/")
        self.email = env.get("ATLASSIAN_EMAIL", "")
        self._token = env.get("ATLASSIAN_API_TOKEN", "")
        self._pat = env.get("ATLASSIAN_PAT", "")
        self.jira_url = (env.get("JIRA_URL") or site).rstrip("/")
        self.confluence_url = (env.get("CONFLUENCE_URL") or (site + "/wiki" if site else "")).rstrip("/")
        self.sprint_field = env.get("JIRA_SPRINT_FIELD", DEFAULT_SPRINT_FIELD)
        self.points_field = env.get("JIRA_POINTS_FIELD", DEFAULT_POINTS_FIELD)
        if self._pat:
            self.mode = "server"
        elif self.email and self._token:
            self.mode = "cloud"
        else:
            self.mode = None

    def auth_header(self) -> str:
        if self.mode == "server":
            return f"Bearer {self._pat}"
        if self.mode == "cloud":
            raw = f"{self.email}:{self._token}".encode()
            return "Basic " + base64.b64encode(raw).decode()
        raise NotConfigured(
            "No Atlassian credentials. Set ATLASSIAN_SITE, ATLASSIAN_EMAIL and ATLASSIAN_API_TOKEN "
            "(Cloud) or JIRA_URL/CONFLUENCE_URL and ATLASSIAN_PAT (Server/Data Center).")

    def require(self, product: str) -> str:
        self.auth_header()
        url = self.jira_url if product == "jira" else self.confluence_url
        if not url:
            var = "JIRA_URL" if product == "jira" else "CONFLUENCE_URL"
            raise NotConfigured(f"No {product.capitalize()} URL. Set ATLASSIAN_SITE or {var}.")
        return url


# --------------------------------------------------------------------------- HTTP (GET only)

def http_get(url: str, headers: dict) -> tuple[int, dict, bytes]:
    request = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            return response.status, dict(response.headers), response.read()
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers or {}), exc.read() if exc.fp else b""
    except urllib.error.URLError as exc:
        raise RequestFailed(f"Could not reach {urllib.parse.urlsplit(url).netloc}: {exc.reason}") from None


class Client:
    """Sends authenticated GET requests. `fetch` is injectable for tests."""

    def __init__(self, config: Config, fetch=http_get, sleep=time.sleep):
        self.config = config
        self.fetch = fetch
        self.sleep = sleep

    def get_json(self, base: str, path: str, params: dict | None = None) -> dict:
        query = urllib.parse.urlencode({k: v for k, v in (params or {}).items() if v is not None})
        url = f"{base}{path}" + (f"?{query}" if query else "")
        headers = {"Authorization": self.config.auth_header(), "Accept": "application/json"}
        for attempt in range(2):
            status, resp_headers, body = self.fetch(url, headers)
            if status == 429 and attempt == 0:
                self.sleep(min(int(resp_headers.get("Retry-After", "5") or 5), 30))
                continue
            break
        if status == 200:
            return json.loads(body.decode("utf-8") or "{}")
        hint = {
            401: "the token is missing, wrong or expired",
            403: "your account can't see this (check permissions)",
            404: "not found (check the ID, the URL and your permissions)",
            429: "rate limited by Atlassian; try again later",
        }.get(status, "unexpected response")
        where = urllib.parse.urlsplit(url).path
        raise RequestFailed(f"GET {where} returned HTTP {status}: {hint}.")


# --------------------------------------------------------------------------- Jira

def jira_myself(client: Client) -> dict:
    base = client.config.require("jira")
    path = "/rest/api/3/myself" if client.config.mode == "cloud" else "/rest/api/2/myself"
    return client.get_json(base, path)


def jira_fields(client: Client) -> list[dict]:
    base = client.config.require("jira")
    path = "/rest/api/3/field" if client.config.mode == "cloud" else "/rest/api/2/field"
    data = client.get_json(base, path)
    fields = data if isinstance(data, list) else data.get("values", [])
    return sorted(({"id": f.get("id"), "name": f.get("name")} for f in fields), key=lambda f: f["name"] or "")


def jira_search(client: Client, jql: str, limit: int = 500) -> list[dict]:
    cfg = client.config
    base = cfg.require("jira")
    fields = ",".join([
        "issuetype", "summary", "status", "priority", "assignee", "reporter", "created", "updated",
        "resolutiondate", "labels", "fixVersions", "description", "parent", cfg.sprint_field, cfg.points_field,
    ])
    issues: list[dict] = []
    if cfg.mode == "cloud":
        token = None
        while len(issues) < limit:
            page = client.get_json(base, "/rest/api/3/search/jql", {
                "jql": jql, "fields": fields, "maxResults": min(100, limit - len(issues)), "nextPageToken": token})
            issues += page.get("issues", [])
            token = page.get("nextPageToken")
            if page.get("isLast", True) or not token:
                break
    else:
        start = 0
        while len(issues) < limit:
            page = client.get_json(base, "/rest/api/2/search", {
                "jql": jql, "fields": fields, "maxResults": min(100, limit - len(issues)), "startAt": start})
            batch = page.get("issues", [])
            issues += batch
            start += len(batch)
            if not batch or start >= page.get("total", 0):
                break
    return [issue_to_row(issue, cfg) for issue in issues[:limit]]


def issue_to_row(issue: dict, cfg: Config) -> dict:
    f = issue.get("fields", {}) or {}

    def name(obj, key="name"):
        return (obj or {}).get(key, "") if isinstance(obj, dict) else ""

    points = f.get(cfg.points_field)
    if isinstance(points, float) and points.is_integer():
        points = int(points)
    epic = name(f.get("parent"), "key")
    return {
        "Issue key": issue.get("key", ""),
        "Issue Type": name(f.get("issuetype")),
        "Summary": f.get("summary") or "",
        "Status": name(f.get("status")),
        "Priority": name(f.get("priority")),
        "Assignee": name(f.get("assignee"), "displayName"),
        "Reporter": name(f.get("reporter"), "displayName"),
        "Created": f.get("created") or "",
        "Updated": f.get("updated") or "",
        "Resolved": f.get("resolutiondate") or "",
        "Sprint": sprint_names(f.get(cfg.sprint_field)),
        "Story Points": "" if points is None else str(points),
        "Epic Link": epic,
        "Labels": ";".join(f.get("labels") or []),
        "Fix Version/s": ";".join(v.get("name", "") for v in f.get("fixVersions") or []),
        "Description": text_of(f.get("description")),
    }


def sprint_names(value) -> str:
    """Cloud returns a list of sprint objects; Server/DC often returns encoded strings."""
    if not value:
        return ""
    items = value if isinstance(value, list) else [value]
    names = []
    for item in items:
        if isinstance(item, dict):
            names.append(item.get("name", ""))
        else:
            match = re.search(r"name=([^,\]]+)", str(item))
            names.append(match.group(1) if match else str(item))
    return ";".join(n for n in names if n)


def text_of(value) -> str:
    """Flatten a Jira description: plain text (v2) or Atlassian Document Format (v3)."""
    if value is None:
        return ""
    if isinstance(value, str):
        return value.strip()
    blocks: list[str] = []

    def walk(node, out: list[str]):
        if isinstance(node, dict):
            if node.get("type") == "text":
                out.append(node.get("text", ""))
            elif node.get("type") == "hardBreak":
                out.append("\n")
            for child in node.get("content", []) or []:
                walk(child, out)
                if isinstance(child, dict) and child.get("type") in {"paragraph", "heading", "listItem", "codeBlock"}:
                    out.append("\n")
        elif isinstance(node, list):
            for child in node:
                walk(child, out)

    walk(value, blocks)
    return re.sub(r"\n{2,}", "\n", "".join(blocks)).strip()


# --------------------------------------------------------------------------- Confluence

class StorageToText(HTMLParser):
    """Convert Confluence storage format (XHTML) to readable text."""

    BLOCKS = {"p", "div", "br", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "li", "table", "ul", "ol"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.list_depth = 0
        self.in_cell = False

    def handle_starttag(self, tag, attrs):
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.parts.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag in {"ul", "ol"}:
            self.list_depth += 1
        elif tag == "li":
            self.parts.append("\n" + "  " * (self.list_depth - 1) + "- ")
        elif tag == "tr":
            self.parts.append("\n|")
        elif tag in {"td", "th"}:
            self.in_cell = True
            self.parts.append(" ")
        elif tag in {"p", "div"}:
            self.parts.append("\n\n")
        elif tag == "br":
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"ul", "ol"}:
            self.list_depth = max(0, self.list_depth - 1)
            self.parts.append("\n")
        elif tag in {"td", "th"}:
            self.in_cell = False
            self.parts.append(" |")
        elif tag == "table":
            self.parts.append("\n")

    def handle_data(self, data):
        text = re.sub(r"\s+", " ", data)
        if self.in_cell or text.strip():
            self.parts.append(text)

    def text(self) -> str:
        joined = "".join(self.parts)
        joined = re.sub(r"[ \t]+\n", "\n", joined)
        joined = re.sub(r"\n{3,}", "\n\n", joined)
        return joined.strip()


def storage_to_text(html: str) -> str:
    parser = StorageToText()
    parser.feed(html or "")
    parser.close()
    return parser.text()


def page_id_from(value: str) -> str:
    value = value.strip()
    if value.isdigit():
        return value
    match = re.search(r"/pages/(\d+)", value) or re.search(r"[?&]pageId=(\d+)", value)
    if not match:
        raise ValueError(f"Can't find a page ID in '{value}'. Pass the numeric ID or the page URL.")
    return match.group(1)


def confluence_page(client: Client, id_or_url: str) -> dict:
    cfg = client.config
    base = cfg.require("confluence")
    page_id = page_id_from(id_or_url)
    if cfg.mode == "cloud":
        data = client.get_json(base, f"/api/v2/pages/{page_id}", {"body-format": "storage"})
        storage = ((data.get("body") or {}).get("storage") or {}).get("value", "")
        version = data.get("version") or {}
        return {
            "id": data.get("id", page_id), "title": data.get("title", ""), "space": data.get("spaceId", ""),
            "version": version.get("number", ""), "updated": version.get("createdAt", ""),
            "url": base + ((data.get("_links") or {}).get("webui") or ""), "text": storage_to_text(storage),
        }
    data = client.get_json(base, f"/rest/api/content/{page_id}", {"expand": "body.storage,version,space"})
    storage = ((data.get("body") or {}).get("storage") or {}).get("value", "")
    version = data.get("version") or {}
    return {
        "id": data.get("id", page_id), "title": data.get("title", ""), "space": (data.get("space") or {}).get("key", ""),
        "version": version.get("number", ""), "updated": version.get("when", ""),
        "url": base + ((data.get("_links") or {}).get("webui") or ""), "text": storage_to_text(storage),
    }


def confluence_search(client: Client, cql: str, limit: int = 25) -> list[dict]:
    cfg = client.config
    base = cfg.require("confluence")
    if cfg.mode == "cloud":
        data = client.get_json(base, "/rest/api/search", {"cql": cql, "limit": limit})
        return [{
            "id": (r.get("content") or {}).get("id", ""), "title": (r.get("content") or {}).get("title") or r.get("title", ""),
            "updated": r.get("lastModified", ""), "url": base + (r.get("url") or ""),
        } for r in data.get("results", [])]
    data = client.get_json(base, "/rest/api/content/search", {"cql": cql, "limit": limit, "expand": "version"})
    return [{
        "id": r.get("id", ""), "title": r.get("title", ""), "updated": (r.get("version") or {}).get("when", ""),
        "url": base + ((r.get("_links") or {}).get("webui") or ""),
    } for r in data.get("results", [])]


# --------------------------------------------------------------------------- output and CLI

def rows_to_csv(rows: list[dict]) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def page_to_text(page: dict) -> str:
    header = (f"# {page['title']}\n\nSource: Confluence page {page['id']} (space {page['space']}), "
              f"version {page['version']}, last updated {page['updated']}\n{page['url']}\n\n")
    return header + page["text"] + "\n"


def main(argv: list[str] | None = None, env: dict | None = None, fetch=http_get, out=None) -> int:
    out = out or sys.stdout
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check", help="confirm configuration and connection")
    sub.add_parser("jira-fields", help="list Jira field IDs and names")
    p_search = sub.add_parser("jira-search", help="search Jira issues with JQL")
    p_search.add_argument("--jql", required=True)
    p_search.add_argument("--limit", type=int, default=500)
    p_search.add_argument("--format", choices=["csv", "json"], default="csv")
    p_page = sub.add_parser("confluence-page", help="read a Confluence page")
    p_page.add_argument("page", help="numeric page ID or page URL")
    p_page.add_argument("--format", choices=["text", "json"], default="text")
    p_csearch = sub.add_parser("confluence-search", help="search Confluence with CQL")
    p_csearch.add_argument("--cql", required=True)
    p_csearch.add_argument("--limit", type=int, default=25)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return EXIT_BAD_ARGS if exc.code else 0

    client = Client(Config(env), fetch=fetch)
    try:
        if args.command == "check":
            client.config.auth_header()
            lines = [f"Mode: {client.config.mode}"]
            if client.config.jira_url:
                me = jira_myself(client)
                lines.append(f"Jira: connected to {client.config.jira_url} as {me.get('displayName', '?')}")
            if client.config.confluence_url:
                client.config.require("confluence")
                lines.append(f"Confluence: {client.config.confluence_url} (credentials set)")
            out.write("\n".join(lines) + "\n")
        elif args.command == "jira-fields":
            for field in jira_fields(client):
                out.write(f"{field['id']}\t{field['name']}\n")
        elif args.command == "jira-search":
            rows = jira_search(client, args.jql, args.limit)
            out.write(json.dumps(rows, indent=2, ensure_ascii=False) + "\n" if args.format == "json" else rows_to_csv(rows))
        elif args.command == "confluence-page":
            page = confluence_page(client, args.page)
            out.write(json.dumps(page, indent=2, ensure_ascii=False) + "\n" if args.format == "json" else page_to_text(page))
        elif args.command == "confluence-search":
            for hit in confluence_search(client, args.cql, args.limit):
                out.write(f"{hit['id']}\t{hit['updated']}\t{hit['title']}\t{hit['url']}\n")
    except NotConfigured as exc:
        sys.stderr.write(f"Not configured: {exc}\n")
        return EXIT_NOT_CONFIGURED
    except ValueError as exc:
        sys.stderr.write(f"{exc}\n")
        return EXIT_BAD_ARGS
    except RequestFailed as exc:
        sys.stderr.write(f"Request failed: {exc}\n")
        return EXIT_REQUEST_FAILED
    return 0


if __name__ == "__main__":
    sys.exit(main())
