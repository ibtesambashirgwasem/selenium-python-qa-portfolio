# Selenium Python QA Testing

## About the project

I tested the SauceDemo website through automated functional
testing using Selenium WebDriver, Python and pytest.

Website: https://www.saucedemo.com/

## Test cases

| Test ID | Test case                          | Status |
| ------- | ---------------------------------- | ------ |
| SEL-001 | Login with valid credentials       | Passed |
| SEL-002 | Login with an invalid password     | Passed |
| SEL-003 | Add a product to the shopping cart | Passed |

## Automation approach

- **Page Object Model (POM)** — Separates page interactions
  from test logic to improve maintainability.
- **Reusable page methods** — Reduce code duplication.
- **pytest fixtures** — Automate browser setup and cleanup
  to ensure each test starts with a fresh browser session.
- **Explicit waits** — Wait for specific element conditions
  to improve test reliability and reduce timing-related flakiness.
- **Assertions** — Verify that actual results match
  expected results.
- **pytest configuration** — Simplifies test execution
  and HTML report generation using `pytest.ini`.

## Test results

- Browser: Google Chrome.
- Tests executed: 3.
- Passed: 3.
- Failed: 0.
- Pass rate: 100%.

## How to run

Python and Google Chrome are required.

Create a virtual environment.

```powershell
python -m venv .venv
```

Activate the virtual environment on Windows.

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies.

```powershell
python -m pip install -r requirements.txt
```

Run the automated tests and generate the HTML report.

```powershell
python -m pytest
```

pytest automatically reads `pytest.ini` to discover tests
and apply the test execution and reporting settings.

Open the HTML test report.

```powershell
start reports/test-report.html
```

## Test evidence

![Selenium automated test results](evidence/Selenium_HTML_Report.png)

[HTML Test Report](reports/test-report.html)

## Tools and technologies

- **Selenium WebDriver** — Browser automation.
- **Python** — Test script development.
- **pytest** — Test execution.
- **pytest-html** — Test reporting.

## Author

Ibtesam Bashir Gwasem
