# Developer-experience standards

- **Predictable naming:** consistent resource and field names; one style (snake_case or camelCase), everywhere.
- **Honest errors:** 4xx for client errors with a machine-readable code and a human message; never 200 for a rejected request.
- **Pagination and limits:** documented page sizes and rate limits; rate-limit headers.
- **Idempotency:** idempotency keys for creates; safe retries.
- **Webhooks:** signed payloads; documented retries and ordering; event IDs for deduplication; a replay endpoint or dashboard.
- **Docs:** OpenAPI per version; the version shown on every endpoint; examples in at least one language; a changelog.
- **Sandbox:** realistic sample data (for example a large schedule) so integrators can test performance and edge cases.
- **Support:** a status page that covers the API; a contact for integrators.
