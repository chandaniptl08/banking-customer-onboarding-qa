# Project 2 — Banking transaction & cyber quality assurance

## Scope and plan

**Objective:** Verify a fictional transaction workflow, data integrity, simulated reviewer permissions and audit history.  
**System under test:** Northstar QA Lab transaction request, review screen, API and SQLite data.  
**Test levels:** Manual functional, boundary, integration, simulated permission checks, regression and acceptance tests.  
**Entry criteria:** Fresh seed includes customer ID 1 and pending transaction ID 1; browser lab and SQL utility running.  
**Exit criteria:** All core tests executed, permission and audit issues assessed, regression and retests documented.  
**Out of scope:** Real financial transfers, actual authentication, attacking external systems, production and regulatory certification.

Epic E2: Transaction review. Feature F3: Create a request; F4: Review and audit.

| ID | User story and acceptance criterion | Risk |
|---|---|---|
| TX-01 | A valid request for an existing customer, unique reference and valid amount creates a PENDING transaction, with a CREATED audit event. | High |
| TX-02 | Unknown customer is rejected; no transaction or orphan record created. | High |
| TX-03 | Amount range is 1 to 1,000,000 integer cents inclusive; outside range rejected. | High |
| TX-04 | Transaction reference is unique; duplicate returns 409. | High |
| TX-05 | Viewer role may not submit approval/rejection; attempt returns 403 and state remains unchanged. | High |
| TX-06 | Reviewer may approve a pending transaction; status and APPROVED audit event must both be saved. | High |
| TX-07 | Reviewer may reject a pending transaction; status and REJECTED audit event must both be saved. | High |
| TX-08 | A finalized transaction cannot be reviewed again; repeat attempt returns 409 and preserves status. | High |

### Manual cases and traceability

Use a fresh reset before starting. For TX-06 and TX-07, create separate pending transactions and use their returned IDs. Use distinct references for every successful creation. Refresh transactions and audit log after each action.

| Test | Requirement | Steps | Expected result |
|---|---|---|---|
| TC-TX-01 | TX-01 | Submit customer 1, 5000 cents, DEMO-002. Refresh records. | 201; PENDING row and CREATED audit entry. |
| TC-TX-02 | TX-02 | Submit customer 999, 5000, unique ref. | 400; no row created. |
| TC-TX-03 | TX-03 | Submit four distinct refs and amounts 0, 1, 1000000, 1000001 cents. | 400, 201, 201, 400 respectively. |
| TC-TX-04 | TX-04 | Submit customer 1, 5000, DEMO-001. | 409; no duplicate row. |
| TC-TX-05 | TX-05 | Review seed ID 1, role viewer, decision APPROVED. | 403; PENDING unchanged, no approval event. |
| TC-TX-06 | TX-06 | Review ID 1, role reviewer, APPROVED. | 200; APPROVED and matching audit event. |
| TC-TX-07 | TX-07 | Review a separate pending record (e.g. ID from TC-TX-01) as reviewer, REJECTED. | 200; REJECTED and matching audit event. |
| TC-TX-08 | TX-08 | Attempt to reject the already-approved ID 1 as reviewer. | 409; status stays APPROVED. |

### SQL for integration and data validation

Interpret and record the output. These queries join structured records by primary/foreign-key IDs, count anomalies and check evidence consistency.

```sql
SELECT t.id, c.name, t.amount_cents, t.status FROM transfers t JOIN customers c ON t.customer_id = c.id ORDER BY t.id;
SELECT t.id, t.reference FROM transfers t LEFT JOIN customers c ON t.customer_id = c.id WHERE c.id IS NULL;
SELECT t.id, t.status FROM transfers t WHERE t.status IN ('APPROVED','REJECTED') AND NOT EXISTS (SELECT 1 FROM audit_log a WHERE a.transfer_id = t.id AND a.action = t.status);
SELECT status, COUNT(*) AS total FROM transfers GROUP BY status ORDER BY status;
SELECT reference, COUNT(*) AS total FROM transfers GROUP BY reference HAVING COUNT(*) > 1;
```

Expected: JOIN results match the UI; no orphan records, finalized transactions missing matching audit events, or duplicate references. Status totals should match the transactions view. If any difference appears, create a defect record and attach actual query output.

### Extend the project

Create at least two additional manual cases (for example blank reference and invalid decision using the test code) and add at least one automated case. Perform smoke tests in a fresh corrected-build instance: open page, list seed data, submit valid synthetic transaction, confirm status and created audit event. Record a release recommendation as a **simulated** post-deployment validation exercise only.

### Cyber QA context

The test targets data minimization, simulated permission decisions, data integrity and audit evidence. Treat PCI and SOX as independent learning topics; do not infer conformity from these toy lab results. This lab does not implement enterprise identity or authorization systems and cannot establish real-world compliance.

See [evidence templates](../evidence/templates.md).
