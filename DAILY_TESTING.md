# Daily Testing Checklist

Use this checklist whenever you want to verify that Economic Butterfly is still working.

The goal is to catch regressions early and keep a simple record of what was checked.
Run the commands from the project root (the folder containing `app.py`, `model.py`,
and `requirements.txt`).

## 1. Prepare the environment

Activate the project's virtual environment first.

**Windows (Command Prompt):**

```bat
.venv\Scripts\activate
```

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

If this is the first run on a new machine, install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## 2. Automated checks

Run these commands in order.

### A. Compile the Python files

```bash
python -m compileall -q .
```

Expected result: no error messages. This checks Python syntax; it does not prove
that the application behaves correctly.

### B. Run the complete test suite

```bash
python -m pytest -q
```

Expected result: all tests pass. Record the number of passed tests and any
failures. Do not describe the project as fully verified if tests fail.

### C. Check the test suite's detailed output (when something fails)

```bash
python -m pytest -v
```

Use this to identify the exact failing test and its error message.

## 3. Manual application smoke test

Start the application:

```bash
python -m streamlit run app.py
```

In the browser, check the following:

- [ ] The application opens without a startup error.
- [ ] The main page and navigation render.
- [ ] The Course section opens and its chapters are accessible.
- [ ] The simulation / experiment controls are visible and usable.
- [ ] A short experiment can be run.
- [ ] Results, tables, or charts appear after the experiment.
- [ ] Changing a shock and running again updates the comparison.
- [ ] No visible Streamlit error appears during these checks.

Stop Streamlit with `Ctrl+C` in the terminal when finished.

## 4. Record the daily result

Add one entry per check. Keep failed checks in the log; do not delete them after
fixing the problem. A history helps us see when a regression first appeared.

| Date | Commit / version | Compile | Pytest | Manual app check | Notes |
| --- | --- | --- | --- | --- | --- |
| YYYY-MM-DD | commit hash | PASS / FAIL | PASS / FAIL (x passed) | PASS / FAIL | Brief notes |

## 5. What to do when a check fails

1. Stop and keep the full error output.
2. Note the date and current Git commit (`git rev-parse --short HEAD`).
3. Identify whether the failure is in compilation, an automated test, or the
   manual application check.
4. Re-run the failing check once to rule out a temporary issue.
5. Do not hide, delete, or weaken a failing test just to get a green result.
6. Fix the underlying problem, add a regression test when appropriate, then run
   the full checklist again.

## Scope and limitations

These checks are a practical daily smoke test, not proof that every economic
assumption is correct or that every possible input and simulation path works.
The automated tests cover only the behaviors they explicitly test. The manual
check covers only the paths listed above.

For changes to the economic model, add focused tests for the affected behavior.
For changes to the interface, manually inspect the changed screens and controls.
