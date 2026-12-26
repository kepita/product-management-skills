<!-- Fictional. Tracking plan changelog, maintained by the Data team. Last updated: Fri 11 Dec 2026 -->

# Tracking plan changelog

> Fictional test data.

| Date | Release | Change | Dashboards to update | Status |
|---|---|---|---|---|
| Wed 9 Dec 2026 | 4.2.1 | `reschedule_confirmed` (client, portal) removed. The Booking service now emits `visit_rescheduled` server-side, with `channel = portal`, `dispatch` or `api`. More reliable: no ad blockers, no lost events on page close. | Looker "Self-service share" tile and the KR2 report (KST-191) | Not done |
| Mon 16 Nov 2026 | 4.2.0 | `RescheduleLinkClicked` gets `customer_company_id` | None | Done |
| Mon 2 Nov 2026 | 4.1.3 | `portal_page_viewed` adds `page = slot_picker` | Funnel dashboard | Done |
