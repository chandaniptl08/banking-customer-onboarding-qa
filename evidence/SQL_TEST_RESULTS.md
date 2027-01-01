# SQL Testing Results

## Project
Banking Customer Onboarding QA Portfolio

## Database
SQLite — Synthetic Banking Practice Database

## SQL Test 1: Customer Data Verification

Query:
```sql
SELECT id, name, age, consent FROM customers;
```

Actual result: 4 customer records returned.

Verified:
- Customer records are stored in the database.
- Customer IDs are present.
- Age values are stored correctly.
- Consent values are represented as 1 (true).

## SQL Test 2: Transaction Data Verification

Query:
```sql
SELECT id, customer_id, amount_cents, status, reference
FROM transfers;
```

Actual result: 4 transaction records returned.

Verified:
- Transaction amounts include minimum and maximum valid boundaries.
- Transaction statuses include PENDING, APPROVED, and REJECTED.
- Customer IDs and transaction references are stored.

## SQL Test 3: Audit Log Verification

Query:
```sql
SELECT id, transfer_id, action, actor
FROM audit_log ORDER BY id;
```

Actual result: 6 audit events returned.

Verified:
- Four transaction creation events.
- One approval event for transfer 2.
- One rejection event for transfer 4.

Observation:
Transfer 3 had a rejection decision in the earlier training-build test, but its rejection audit event was missing. This matched the previously documented BUG-001. The corrected-build retest confirmed the rejection audit event for transfer 4.

## Conclusion

Three read-only SQL queries were executed successfully against the synthetic SQLite database. Customer records, transaction records, and audit events were inspected and compared with application behavior.

This is a simulated training project developed as part of a QA portfolio.
## SQL Test 4: Referential Integrity Verification

Query:
```sql
SELECT t.id, t.customer_id, c.name, t.amount_cents, t.status
FROM transfers t
LEFT JOIN customers c ON t.customer_id = c.id
WHERE c.id IS NULL;
```

Actual result: Column headings returned with no data rows.

Expected result: No orphan transactions.

Outcome: PASS

Conclusion: All existing transactions reference valid customer records in the database.