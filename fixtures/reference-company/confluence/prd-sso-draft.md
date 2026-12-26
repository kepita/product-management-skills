<!-- Fictional Confluence export. Space: PROD · Page: PRD: Enterprise SSO (draft) · Owner: Joost Bakker · Last updated: Thu 14 Jan 2027 · Status: Draft -->

# PRD: Enterprise SSO (draft)

> Fictional test data.

## Solution
Add SAML 2.0 login to Kestrel Dispatch. Admins upload their identity provider's metadata XML. A new "SSO" tab in Settings. Users are redirected to the identity provider on login. Support Azure AD, Okta and Google Workspace.

## Requirements
1. SAML login for Dispatch.
2. Metadata upload in Settings.
3. Map identity-provider groups to Kestrel roles (KST-252).
4. Just-in-time user creation.
5. Audit logs for logins.

## Timeline
Kite, Q1 2027.

## Open
- Field app login?
- What happens to existing passwords?
