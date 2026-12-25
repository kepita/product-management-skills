# Bug triage before a release

| Severity | Meaning | Default for the release |
|---|---|---|
| S1 | Data loss, security hole, outage, or a core flow broken for everyone | Blocks |
| S2 | A core flow broken for some users, or a legal or contractual requirement not met | Blocks, unless limited by a flag or with a safe workaround and a named waiver |
| S3 | A non-core flow broken, or a core flow degraded with a workaround | Ships as a known issue with a fix date |
| S4 | Cosmetic | Ships |

Also ask: is it new in this release (a regression) or already in production? A bug already in production doesn't block this release, unless the release makes it worse or more visible.

Legal and contractual requirements (accessibility, privacy, SLAs) can make a bug blocking whatever its severity label.
