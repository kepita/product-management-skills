"""Tests for atlassian_fetch.py. All HTTP is faked: no network calls are made."""
import base64
import csv
import io
import json
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import atlassian_fetch as af  # noqa: E402

CLOUD_ENV = {"ATLASSIAN_SITE": "https://kestrel.atlassian.net", "ATLASSIAN_EMAIL": "mira@kestrel.example",
             "ATLASSIAN_API_TOKEN": "secret-token-123"}
SERVER_ENV = {"JIRA_URL": "https://jira.kestrel.example", "CONFLUENCE_URL": "https://wiki.kestrel.example",
              "ATLASSIAN_PAT": "secret-pat-456"}


class FakeAtlassian:
    """Returns canned responses keyed by URL path and records every request."""

    def __init__(self, routes):
        self.routes = routes
        self.calls = []

    def __call__(self, url, headers):
        parts = urlsplit(url)
        self.calls.append({"path": parts.path, "query": parse_qs(parts.query), "headers": headers})
        handler = self.routes.get(parts.path)
        if handler is None:
            return 404, {}, b"{}"
        status, body = handler(parse_qs(parts.query)) if callable(handler) else handler
        return status, {}, json.dumps(body).encode()


def run(argv, env, fake):
    out = io.StringIO()
    code = af.main(argv, env=env, fetch=fake, out=out)
    return code, out.getvalue()


ADF = {"type": "doc", "content": [
    {"type": "paragraph", "content": [{"type": "text", "text": "Customers pick a new slot."}]},
    {"type": "paragraph", "content": [{"type": "text", "text": "Behind a flag."}]},
]}


def cloud_issue(key, summary, points=None, sprint="KST Sprint 48"):
    return {"key": key, "fields": {
        "issuetype": {"name": "Story"}, "summary": summary, "status": {"name": "Done"},
        "priority": {"name": "High"}, "assignee": {"displayName": "Julia Nowak"},
        "reporter": {"displayName": "Tom Berger"}, "created": "2026-10-14T11:05:00.000+0200",
        "updated": "2026-12-04T15:12:00.000+0100", "resolutiondate": "2026-12-04T15:12:00.000+0100",
        "labels": ["portal", "smart-rescheduling"], "fixVersions": [{"name": "4.2.0"}],
        "description": ADF, "parent": {"key": "KST-100"},
        "customfield_10020": [{"id": 47, "name": "KST Sprint 47"}, {"id": 48, "name": sprint}],
        "customfield_10016": points,
    }}


def test_not_configured_exits_2_without_calling_anything():
    fake = FakeAtlassian({})
    code, _ = run(["jira-search", "--jql", "project = KST"], {}, fake)
    assert code == af.EXIT_NOT_CONFIGURED
    assert fake.calls == []
    assert run(["check"], {}, fake)[0] == af.EXIT_NOT_CONFIGURED


def test_cloud_uses_basic_auth_and_enhanced_search_with_pagination():
    pages = {
        None: {"issues": [cloud_issue("KST-112", "Let customers pick a new slot", 8.0)], "nextPageToken": "p2", "isLast": False},
        "p2": {"issues": [cloud_issue("KST-115", "Reschedule cut-off", None)], "isLast": True},
    }
    fake = FakeAtlassian({"/rest/api/3/search/jql": lambda q: (200, pages[q.get("nextPageToken", [None])[0]])})
    code, output = run(["jira-search", "--jql", "project = KST AND sprint = 48"], CLOUD_ENV, fake)
    assert code == 0
    expected = "Basic " + base64.b64encode(b"mira@kestrel.example:secret-token-123").decode()
    assert all(c["headers"]["Authorization"] == expected for c in fake.calls)
    assert len(fake.calls) == 2 and fake.calls[0]["query"]["jql"] == ["project = KST AND sprint = 48"]
    rows = list(csv.DictReader(io.StringIO(output)))
    assert list(rows[0].keys()) == af.EXPORT_COLUMNS
    assert rows[0]["Issue key"] == "KST-112"
    assert rows[0]["Story Points"] == "8"
    assert rows[0]["Sprint"] == "KST Sprint 47;KST Sprint 48"
    assert rows[0]["Epic Link"] == "KST-100"
    assert rows[0]["Labels"] == "portal;smart-rescheduling"
    assert rows[0]["Description"] == "Customers pick a new slot.\nBehind a flag."
    assert rows[1]["Story Points"] == ""


def test_server_uses_bearer_token_v2_search_and_parses_sprint_strings():
    issue = cloud_issue("KST-121", "Send SMS confirmation", 5)
    issue["fields"]["description"] = "Blocked: SMS contract not signed."
    issue["fields"]["customfield_10020"] = [
        "com.atlassian.greenhopper.service.sprint.Sprint@1f2[id=48,rapidViewId=3,state=CLOSED,name=KST Sprint 48,startDate=x]"]
    pages = {"0": {"startAt": 0, "total": 2, "issues": [issue]}, "1": {"startAt": 1, "total": 2, "issues": [issue]}}
    fake = FakeAtlassian({"/rest/api/2/search": lambda q: (200, pages[q["startAt"][0]])})
    code, output = run(["jira-search", "--jql", "key = KST-121", "--format", "json"], SERVER_ENV, fake)
    assert code == 0
    assert fake.calls[0]["headers"]["Authorization"] == "Bearer secret-pat-456"
    rows = json.loads(output)
    assert len(rows) == 2
    assert rows[0]["Sprint"] == "KST Sprint 48"
    assert rows[0]["Description"] == "Blocked: SMS contract not signed."


def test_custom_field_ids_come_from_environment():
    issue = cloud_issue("KST-1", "x")
    issue["fields"]["customfield_10099"] = 3
    fake = FakeAtlassian({"/rest/api/3/search/jql": (200, {"issues": [issue], "isLast": True})})
    env = {**CLOUD_ENV, "JIRA_POINTS_FIELD": "customfield_10099"}
    _, output = run(["jira-search", "--jql", "key = KST-1", "--format", "json"], env, fake)
    assert json.loads(output)[0]["Story Points"] == "3"
    assert "customfield_10099" in fake.calls[0]["query"]["fields"][0]


def test_confluence_cloud_page_from_url_is_converted_to_text():
    storage = ("<h1>Weekly product sync</h1><p>Attendees: Elena, Mira</p><ul><li>SSO moves to January</li>"
               "<li>Spike approved</li></ul><table><tr><th>Action</th><th>Owner</th></tr>"
               "<tr><td>Sign SMS contract</td><td>Pieter</td></tr></table>")
    page = {"id": "98765", "title": "Weekly product sync, 3 Dec 2026", "spaceId": "131073",
            "version": {"number": 4, "createdAt": "2026-12-03T16:20:00Z"},
            "body": {"storage": {"value": storage}}, "_links": {"webui": "/spaces/PROD/pages/98765"}}
    fake = FakeAtlassian({"/wiki/api/v2/pages/98765": (200, page)})
    url = "https://kestrel.atlassian.net/wiki/spaces/PROD/pages/98765/Weekly+product+sync"
    code, output = run(["confluence-page", url], CLOUD_ENV, fake)
    assert code == 0
    assert fake.calls[0]["query"]["body-format"] == ["storage"]
    assert output.startswith("# Weekly product sync, 3 Dec 2026")
    assert "# Weekly product sync\n" in output
    assert "- SSO moves to January" in output and "- Spike approved" in output
    assert "| Sign SMS contract | Pieter |" in output
    assert "version 4" in output


def test_confluence_search_server():
    results = {"results": [{"id": "55", "title": "Q4 2026 OKRs", "version": {"when": "2026-12-01T09:00:00Z"},
                            "_links": {"webui": "/display/PROD/Q4+2026+OKRs"}}]}
    fake = FakeAtlassian({"/rest/api/content/search": (200, results)})
    code, output = run(["confluence-search", "--cql", "space = PROD and title ~ OKR"], SERVER_ENV, fake)
    assert code == 0
    assert output == "55\t2026-12-01T09:00:00Z\tQ4 2026 OKRs\thttps://wiki.kestrel.example/display/PROD/Q4+2026+OKRs\n"


def test_errors_explain_the_cause_and_never_leak_credentials(capsys):
    fake = FakeAtlassian({"/rest/api/3/search/jql": (401, {"message": "unauthorized"})})
    code, _ = run(["jira-search", "--jql", "project = KST"], CLOUD_ENV, fake)
    err = capsys.readouterr().err
    assert code == af.EXIT_REQUEST_FAILED
    assert "HTTP 401" in err and "token" in err
    assert "secret-token-123" not in err and "mira@kestrel.example" not in err


def test_rate_limit_is_retried_once():
    responses = iter([(429, {"Retry-After": "2"}, b"{}"), (200, {}, json.dumps({"displayName": "Mira Jansen"}).encode())])
    calls = []

    def fetch(url, headers):
        calls.append(url)
        return next(responses)

    client = af.Client(af.Config(CLOUD_ENV), fetch=fetch, sleep=lambda s: calls.append(f"slept {s}"))
    assert af.jira_myself(client)["displayName"] == "Mira Jansen"
    assert calls[1] == "slept 2"


def test_only_get_requests_exist():
    source = Path(af.__file__).read_text()
    assert 'method="GET"' in source
    for verb in ("POST", "PUT", "PATCH", "DELETE"):
        assert f'method="{verb}"' not in source


def test_page_id_parsing():
    assert af.page_id_from("12345") == "12345"
    assert af.page_id_from("https://x.atlassian.net/wiki/spaces/P/pages/678/Title") == "678"
    assert af.page_id_from("https://wiki.x.example/pages/viewpage.action?pageId=91") == "91"
    code, _ = run(["confluence-page", "not-a-page"], CLOUD_ENV, FakeAtlassian({}))
    assert code == af.EXIT_BAD_ARGS
