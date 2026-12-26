# Versioning and deprecation policy (starting point)

**Breaking changes** (need a new major version, or the deprecation process):
- removing or renaming a field, endpoint, parameter or event
- changing a field's type or meaning
- making an optional input required
- changing error codes or status codes clients rely on
- changing authentication or required scopes

**Additive changes** (allowed inside a version):
- new endpoints, optional parameters, response fields, events
- new enum values only where the docs say clients must ignore unknown values

**Deprecation process:**
1. **Announce:** in the changelog, by email to the integrators who use it (from usage data), and in the docs.
2. **Send headers on affected responses:**
   - `Deprecation` (RFC 9745) when it's deprecated
   - `Sunset` (RFC 8594) with the removal date
   - a `Link` to the migration guide
3. **Wait out the notice period:** at least 6 months for a version and 90 days for a field, unless security requires faster. Remove nothing before the announced date.
4. **Remind integrators** at T-60, T-30 and T-7, using the usage data to target those still calling.
5. **Remove** after the date; monitor errors; keep the migration guide.

Write the policy down, publish it, and check every release against it.
