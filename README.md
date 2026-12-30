# Banking QA Portfolio for Junior QA Testing Analyst

**Start here.** This is a ready-to-run, fictional training lab based on Brooksource's banking QA job description. It contains two projects, a local demo application, starter tests, SQL validation exercises, test plans and blank evidence templates. No real customer or card data, credentials, payments or employer systems are involved. The code is an assistant-prepared starter; the candidate's portfolio evidence should come from their own practice, extensions and observations.

## What you will build and demonstrate

1. **Banking Customer Onboarding QA** — review user stories, develop test scenarios, use boundary value analysis, execute tests manually, record defects and retest corrected behavior.
2. **Banking Transaction & Cyber QA** — test fictional transaction workflow, validate the UI/API/database relationship with SQL, verify simulated role permissions and audit trail behavior, run and expand basic Python automation.

Plan for ~12–16 hours at beginner pace; split into 4–6 sessions. You can complete the labs before applying if you start now. The job posting says applications are accepted until at least December 31, 2026; apply sooner when you are ready.

## 1. Set up on Windows (PowerShell)

1. Extract this ZIP into a local folder. If Python 3 is not installed, install it first from Python's official website; verify in PowerShell with `py -3 --version` (or `python --version`).
2. Open the extracted Banking_QA_Portfolio folder in File Explorer, click the address bar, type `powershell`, and press Enter.
3. Run: `py -3 app.py --reset`. Keep that window open. If the `py` command is unavailable but `python` works, replace `py -3` with `python` in every command.
4. Open **http://127.0.0.1:8000** in your browser. You should see the Northstar QA Lab. If port 8000 is busy, use `py -3 app.py --reset --port 8001` and substitute port 8001 in the browser address.
5. Use a second PowerShell window in the same folder for SQL and automation. This app is local-only and all data is synthetic. Never supply actual customer or banking information.

To stop the server, press Ctrl+C. The app starts with one test customer and one pending transaction. A reset deletes earlier local practice data; save screenshots and notes before resetting. All tests labeled "fresh seed" expect a reset.

Mac/Linux: use `python3` in a terminal in place of `py -3`. The lab has no third-party Python dependencies.

## 2. Execute the projects

- Read [Project 1](project_1_onboarding/test_plan.md) and [Project 2](project_2_transaction_qa/test_plan.md).
- Review the acceptance criteria before testing. Add at least two new tests of your own per project (do not just copy the starter cases).
- Run the starter tests manually in the browser. Record actual behavior, pass/fail, a date and screenshot filenames in the evidence templates. Save screenshots in the evidence folder. When a result differs, log a defect with reproducible steps, severity, expected/actual results, and the build.
- Run the supplied SQL queries. Explain the results in your own words. Write and execute one additional SELECT and one JOIN or aggregate query.
- Follow [Agile and test management practice](AGILE_AND_ATDD.md). Use a real personal Azure DevOps practice board only if you have access, or keep the supplied local issue tracker. Do not list Azure DevOps experience unless you actually use it.
- Repeat failed tests on the corrected build and run regression checks. Record evidence and write a release recommendation based on the results.

## 3. Automation and retesting

In your second PowerShell window, run the test suite against a fresh temporary database (it does **not** use your manual-testing data):

```powershell
py -3 -m unittest -v test_qa
```

The starter training build intentionally contains defects. Unexpected failures should be investigated; failures in the deliberately flawed behavior are learning opportunities, not application crashes. Save your own run output:

```powershell
py -3 -m unittest -v test_qa 2>&1 | Tee-Object evidence/my_training_run.txt
```

Stop the manual server with Ctrl+C, then start the corrected version:

```powershell
py -3 app.py --fixed --reset
```

Reproduce each previously failed manual case, then rerun representative passing cases. In your second window, run:

```powershell
$env:QA_BUILD = "fixed"
py -3 -m unittest -v test_qa 2>&1 | Tee-Object evidence/my_fixed_run.txt
Remove-Item Env:QA_BUILD
```

For Mac/Linux, substitute `QA_BUILD=fixed python3 -m unittest -v test_qa` for the fixed suite. The supplied unit test verifies the helper's amount boundaries; see the TDD exercise for how to add a test-first change of your own.

## 4. Your personal portfolio checklist

- [ ] Both requirements/test plans reviewed and annotated.
- [ ] At least 14 core manual checks executed, actual outcomes recorded, plus 4 personally designed cases.
- [ ] At least two observed defects documented, with corrected-build retest evidence.
- [ ] All SQL practice queries run, plus two original queries.
- [ ] Starter automated suite executed; at least two automated tests written/extended by you.
- [ ] A simulated sprint backlog, stand-up notes, defect triage and retrospective.
- [ ] A short evidence-based release summary with known limitations.
- [ ] You can explain one manual test, one SQL query, one defect and one automated test without reading a script.

## 5. Quality, ethics and scope

This educational lab is not a real bank or security assessment. Its role selector simulates authorization decisions; it is not authentication or a production security control. No claims of compliance, penetration testing, PCI/SOX certification, actual production support or enterprise tool experience are warranted. Research basic PCI/SOX concepts separately if desired and describe only the level actually learned.

The job also asks for collaboration, enterprise integration and Agile ceremonies. Simulate these through documented walkthroughs and feedback from a friend or mentor; distinguish individual practice from real teamwork. Treat Azure DevOps, integration with enterprise platforms, formal regulatory standards, and real production exposure as learning gaps.

## 6. Resume wording — only after you personally complete the relevant work

**Personal QA Portfolio | Banking Customer Onboarding**  
- Designed and executed manual functional, negative, boundary-value and regression tests from user stories and acceptance criteria; documented expected/actual results and defects.
- Retested corrected behavior and maintained a traceability matrix and test execution summary.

**Personal QA Portfolio | Banking Transaction & Cyber QA**  
- Validated simulated transaction workflows and role-based permission rules through UI/API integration testing and SQLite queries, including database and audit-event checks.
- Executed and extended Python unittest regression checks; tracked defects and retests, and documented simulated Agile sprint activities.

Add exact case/query counts only from your own completed evidence. If you used Azure DevOps, add the specific work you performed (e.g., created a backlog and tracked bugs). Keep personal projects separate from employment. The resume draft delivered with this kit is written for guided projects in progress, not fabricated completed experience; update it once you have verified your own results.

