# Non-functional requirements checklist

| Area | Ask | Typical requirement |
|---|---|---|
| Privacy (GDPR) | New personal data? Photos, free text, location? Who sees it, how long is it kept? | Data minimization, EU storage, retention period, deletion, notice to users; DPIA screening with legal |
| Accessibility | Customer-facing? | WCAG 2.2 AA (European Accessibility Act for consumer services); keyboard and screen-reader support; tested with assistive technology |
| Security | New inputs, uploads, permissions? | File type and size checks, malware scanning, role-based access, audit log |
| Performance | Slow networks, large data? | Load time targets (e.g. under 2 s on 4G), progress and resume for uploads |
| Availability | Part of an SLA? | Same SLA as the surrounding product; degradation behavior |
| Localization | Which languages and regions? | Translatable strings, local formats (dates, numbers, time zones) |
| Observability | How will we know it works? | Events for the success metrics (see tracking-plan), error logging, alerts |
| Compatibility | Which devices, browsers, app versions? | Supported matrix; behavior on older app versions |
