# SQL patterns

Generic SQL; adapt table and column names, and the date functions of your warehouse. Always state the time zone and exclude test accounts.

## Funnel (ordered steps per id)
```sql
WITH s1 AS (SELECT visit_id, MIN(ts) AS t1 FROM events WHERE event = 'reschedule_link_clicked' GROUP BY visit_id),
     s2 AS (SELECT e.visit_id, MIN(e.ts) AS t2 FROM events e JOIN s1 ON e.visit_id = s1.visit_id
            WHERE e.event = 'portal_page_viewed' AND e.page = 'slot_picker' AND e.ts >= s1.t1 GROUP BY e.visit_id),
     s3 AS (SELECT e.visit_id FROM events e JOIN s2 ON e.visit_id = s2.visit_id
            WHERE e.event = 'reschedule_confirmed' AND e.ts >= s2.t2 GROUP BY e.visit_id)
SELECT (SELECT COUNT(*) FROM s1) AS step1, (SELECT COUNT(*) FROM s2) AS step2, (SELECT COUNT(*) FROM s3) AS step3;
```

## Monthly retention by signup cohort
```sql
WITH cohorts AS (SELECT account_id, DATE_TRUNC('month', signup_date) AS cohort FROM accounts),
     activity AS (SELECT DISTINCT account_id, DATE_TRUNC('month', active_date) AS month FROM account_activity)
SELECT c.cohort, COUNT(DISTINCT c.account_id) AS size,
       DATE_DIFF('month', c.cohort, a.month) AS months_since,
       COUNT(DISTINCT a.account_id) AS active
FROM cohorts c LEFT JOIN activity a ON a.account_id = c.account_id AND a.month >= c.cohort
GROUP BY 1, 3 ORDER BY 1, 3;
```

## Feature adoption by segment
```sql
SELECT a.segment, COUNT(DISTINCT a.account_id) AS accounts,
       COUNT(DISTINCT e.account_id) AS adopters,
       1.0 * COUNT(DISTINCT e.account_id) / COUNT(DISTINCT a.account_id) AS adoption_rate
FROM accounts a LEFT JOIN events e ON e.account_id = a.account_id AND e.event = 'job_completed_offline'
WHERE a.is_test = FALSE
GROUP BY 1;
```
