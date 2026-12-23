---
tags: [product-analytics]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I'm the Head of Product. Write me the SQL for weekly active technicians in the Field app by customer company, for our
warehouse. Table: field_events(event_id, job_id, technician_id, customer_company_id, event, ts_utc). Customers are in
companies(customer_company_id, name, segment, is_test). Save it as analysis.md with the query and how to read it.
