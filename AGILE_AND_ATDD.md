# Agile, ATDD, TDD and defect management practice

## Simulated sprint (individual practice)

Create a local backlog or use a personal Azure DevOps practice project if you have access. The table below contains suggested work items; label the exercise simulated. Do not represent it as employment or actual team ceremonies.

| Work item | Type | Title | Acceptance / done |
|---|---|---|---|
| E1 | Epic | Digital onboarding | Onboarding stories covered |
| E2 | Epic | Transaction review | Transaction stories covered |
| S1 | Story | Verify valid and invalid registration | ONB requirements reviewed, test evidence recorded |
| S2 | Story | Verify transaction integrity and review | TX requirements reviewed, SQL and permission checks recorded |
| T1 | Task | Prepare test data and execute core manual cases | Results entered |
| T2 | Task | Validate SQL joins and data quality | Results archived |
| T3 | Task | Run and extend Python automation | Original tests and log saved |
| T4 | Task | Triage and retest defects | Repro steps, retest, status updated |
| T5 | Task | Regression and release summary | Recommendation based on test evidence |

Plan a two-session sprint per project. Daily stand-up note: What did I finish? What will I test next? What blocked me? In backlog refinement, break down a vague requirement into measurable acceptance criteria. At a sprint review, demonstrate results to a mentor or recording. At retrospective, record one thing that worked and one improvement.

### Azure DevOps practice (optional)
If you have access to a personal Azure DevOps project, create a backlog using the work items above, make test cases or tasks, create bugs with reproduction steps, and move their states from New to Active to Resolved/Closed after verified retest. Take screenshots with personal account details obscured. The local Markdown tracker can substitute for learning the workflow, but is not Azure DevOps experience.

## Acceptance Test-Driven Development (ATDD) practice

Write measurable acceptance examples before executing the app. The supplied Python test methods verify several of these examples. Add a new Given/When/Then scenario of your own, discuss it with a mentor or explain it aloud, and implement the corresponding test.

Example A:
- Given a customer is not registered and consent is true,
- When valid onboarding details are submitted,
- Then an HTTP 201 response is returned and one matching database record is created.

Example B:
- Given a transaction is pending and actor has the simulated viewer role,
- When the viewer requests approval,
- Then HTTP 403 is returned and stored status remains PENDING.

Example C:
- Given a pending transaction and simulated reviewer role,
- When the reviewer rejects it,
- Then status is REJECTED and a corresponding REJECTED audit entry exists.

## Test-Driven Development (TDD) practice

The starter unit test confirms an amount validator accepts only integer cents inside an inclusive range. Practice a new local rule in a separate file (do not change the transaction requirements silently):

1. Create a new `test_reference.py` with a unittest test expressing a new proposed rule: references in a separate training feature must begin with DEMO-. Write a second test for a missing prefix.
2. Run the test before implementing the function. Record why it fails (red).
3. Create a small `reference_rule.py` function called `is_demo_reference(value)` that returns whether a nonempty string starts with the required prefix and has characters after it. Import it from your tests, rerun and record passing results (green).
4. Refactor your function or test names without changing behavior and rerun (refactor). This demonstrates the learning cycle without falsely claiming enterprise TDD experience.

## Defect management

Record bugs using the evidence template. Severity reflects impact on requirements; priority reflects urgency. Reproduce the issue, gather evidence, assign a status, record the correction build and retest. Do not close an issue until the relevant failure is verified corrected. Run related regression cases. If you cannot reproduce a defect, document the attempt, not an invented result.
