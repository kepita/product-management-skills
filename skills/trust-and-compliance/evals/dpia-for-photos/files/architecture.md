# Portal architecture (fictional)

- **Stack:** TypeScript (Node.js 22) API and a React front end. Shares the scheduling service with Dispatch.
- **Data residency:** all customer data, including end customers' names, addresses and phone numbers, is stored in the EU (Frankfurt region).
- **File uploads:** the portal has no upload support today. The Field app uploads job photos (JPEG, PNG or HEIC, max 10 MB each, max 20 per job) to an EU object store; they're retained until 24 months after the job closes.
- **Feature flags:** per customer company, managed in Dispatch admin (`portal_self_reschedule`, `sms_notifications`).
- **Accessibility:** target WCAG 2.2 AA; automated axe checks run on the reschedule flow since 4 Dec 2026 (KST-116, in progress).
