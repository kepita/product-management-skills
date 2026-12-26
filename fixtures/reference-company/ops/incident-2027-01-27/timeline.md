<!-- Fictional. Incident timeline: database failover, Wed 27 Jan 2027. Incident lead: Noor Haddad (VP Engineering). Written up 16:10 CET -->

# Incident timeline: database failover, Wednesday 27 January 2027

> Fictional test data. All times CET. Affected: Kestrel Dispatch and the Customer Portal, all customers. Kestrel Field kept working offline.

| Time | What happened |
|---|---|
| 13:58 | The storage volume of the primary database reached 100%. Writes start failing. |
| 14:02 | Alert fires: error rate above 5%. Incident opened (sev 1). |
| 14:20 | Status page: "Investigating errors in Dispatch and the Customer Portal." |
| 14:38 | Automatic failover to the replica. |
| 14:40–14:42 | Error rate briefly under 5% while the replica takes over. |
| 14:43 | Errors rise again: the application cache was rebuilt with wrong keys after the failover. |
| 14:47–14:53 | **Wrong data shown.** The cache-key bug served some Customer Portal visit pages from the wrong cache entry. 31 end customers who opened their visit page saw **another end customer's visit details**: name, street address, visit time and installation type, from a different maintenance company. Logs identify each page view: 19 by end customers of Climatech, who saw details of Van Dam Klimaattechniek's end customers, and 12 by end customers of Van Dam Klimaattechniek, who saw details of Climatech's end customers. No passwords, payment data or photos involved. |
| 14:53 | Cache disabled for visit pages. Exposure stops. |
| 15:31 | Error rate under 5% after the cache was rebuilt. |
| 15:40 | Monitoring; incident resolved at 15:55. |

## Notes
- Cause: no alert on database disk usage; a log table grew after the 4.2.1 release. The cache-key bug was in the failover path, never tested.
- Kestrel processes end-customer data on behalf of its customers (data processing agreement, article 9: "notify the customer without undue delay, and at the latest within 24 hours, after becoming aware of a personal data breach").
- No status-page update since 14:20.
