# Project 1 — Banking customer onboarding QA

## Scope and plan

**Objective:** Evaluate the fictional customer onboarding workflow against business and technical requirements.  
**System under test:** Northstar QA Lab, Customer onboarding and records view.  
**Test levels:** Functional, negative, boundary, UI/API/database integration, smoke and regression.  
**Entry criteria:** App running locally; fresh test database; requirements reviewed.  
**Exit criteria:** Core cases executed, observed issues logged, retest evidence and regression results recorded. No unexplained high-priority failures.  
**Out of scope:** Real identities, authentication, production, payment data, non-functional performance tests.

### Epics, features and stories

Epic E1: Digital customer onboarding. Feature F1: Customer submission; F2: Customer record display.

| ID | User story and acceptance criterion | Risk |
|---|---|---|
| ONB-01 | As an applicant, I can submit a name 1–50 characters, unique synthetic .test email, valid age and consent; successful submission is saved and returns HTTP 201. | High |
| ONB-02 | As an applicant, I receive a rejection when age is outside 18–120 inclusive; ages 18 and 120 accepted. | High |
| ONB-03 | Consent is required; absence of consent is rejected and no customer is saved. | High |
| ONB-04 | Existing email must be unique regardless of capitalization; duplicate submissions return HTTP 409. | High |
| ONB-05 | Missing or whitespace-only name is rejected; invalid inputs do not create records. | Medium |
| ONB-06 | Customer record listing displays ID, name, age and consent but not email. | Medium |

### Manual test cases and requirements traceability

Reset the app before beginning. Use a different .test email for every successful registration. After each test, record actual outcome in your own execution log and capture a screenshot if applicable. Expected results are based on requirements (not on the potentially flawed app).

| Test ID | Requirement | Test steps / synthetic input | Expected result |
|---|---|---|---|
| TC-ONB-01 | ONB-01 | Enter Taylor Demo, taylor@example.test, age 25, consent checked; submit. Refresh customer records. | 201; one Taylor record visible. |
| TC-ONB-02a | ONB-02 | Submit age 17 with a new valid .test email, name and consent. | 400; no new record. |
| TC-ONB-02b | ONB-02 | Submit age 18, then age 120; distinct valid .test emails. | Both 201; both saved. |
| TC-ONB-02c | ONB-02 | Submit age 121 with fresh email. | 400; no new record. |
| TC-ONB-03 | ONB-03 | Enter valid unique details, uncheck consent, submit. | 400; record not created. |
| TC-ONB-04 | ONB-04 | Fresh seed has alex@example.test. Enter Alex Other, ALEX@example.test, age 30, consent checked. | 409; count for lowercased email remains 1. |
| TC-ONB-05 | ONB-05 | Enter whitespace name with valid new .test email, age 25 and consent. | 400; no record created. |
| TC-ONB-06 | ONB-06 | Refresh customers; inspect returned fields. | No email field displayed. |

### SQL validation exercises

Run through `py -3 sql_check.py "SELECT ...;"` in a second PowerShell window while the app is running. Copy the SELECT statements below.

```sql
SELECT id, name, age, consent FROM customers ORDER BY id;
SELECT lower(email) AS normalized_email, COUNT(*) AS matches FROM customers GROUP BY lower(email) HAVING COUNT(*) > 1;
SELECT COUNT(*) AS invalid_count FROM customers WHERE age < 18 OR age > 120 OR consent <> 1;
```

Expected: rows match the successful manual submissions; duplicate query should return no rows; invalid_count should equal 0. If not, document discrepancy. Distinguish actual training-build behavior from expected behavior.

### Extend the project

Design and execute at least two additional cases. Consider name length boundaries (50/51), blank age, different valid emails, and invalid non-.test addresses. Record requirement, steps, input, expected outcome and actual outcome. Add one case to `test_qa.py` and run it.

### Deliverables

Your annotated requirement list, manual execution log, screenshots, defect report(s), SQL query output, corrected-build retest and summary. Use [templates](../evidence/templates.md).
