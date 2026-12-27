# Demo Web Shop - Advanced Playwright Python Automation

Starter QA automation project for https://demowebshop.tricentis.com using Python, Playwright, Pytest, Page Object Model, HTTP smoke checks, optional SQL Server validation, and GitHub Actions.

## Included coverage

### UI automation
- Homepage title and logo validation
- Product search
- Invalid login validation
- Add product to cart

### HTTP/API smoke checks
- GET requests to homepage, login, registration and search routes
- HTTP status and homepage response content checks

**Important:** Demo Web Shop is a public demo storefront and does not expose a documented public business REST API. The included API folder therefore performs HTTP-level smoke checks against its website routes; it does not pretend these are authenticated REST business API tests. Replace or extend these tests when you have an actual API base URL and API contract.

### Database
- Optional SQL Server connectivity test using a read-only `SELECT 1`
- DB tests skip locally and in CI unless SQL Server environment variables are configured
- No production database credentials are included

## Requirements
- Python 3.10+
- Git
- PyCharm or VS Code
- Internet access to the public Demo Web Shop

## Windows / PyCharm setup

Open terminal in the project root:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium
```

If PowerShell blocks activation, run commands without activation using:
`.venv\Scripts\python.exe -m pip install -r requirements.txt`

## Run tests

Run all tests (DB test skips unless configured):

```powershell
pytest
```

Run UI tests in visible browser:

```powershell
pytest tests/ui --headed --browser chromium
```

Run HTTP smoke tests:

```powershell
pytest tests/api -v
```

Run DB tests:

```powershell
pytest tests/db -v
```

Generate an HTML report locally:

```powershell
pytest --html=report.html --self-contained-html
```

## Environment configuration

Copy `.env.example` to `.env` if you want to configure a different test URL or SQL Server. Do not commit `.env` or secrets to GitHub.

For SQL Server, configure DB_DRIVER, DB_SERVER, DB_DATABASE, DB_USERNAME and DB_PASSWORD. Install the Microsoft ODBC Driver 18 for SQL Server on the machine running tests. The DB test only runs a harmless `SELECT 1`; adapt it to your approved test database schema for real data validation.

## GitHub setup

1. Create a new empty repository on GitHub.
2. Extract this ZIP and open the folder.
3. In terminal, run:

```bash
git init
git add .
git commit -m "Add Demo Web Shop Playwright automation"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

4. Open GitHub repository -> Actions -> Demo Web Shop - Playwright Python CI.
5. Each push or pull request to main/master triggers UI and HTTP smoke tests.
6. Download `playwright-test-reports` from the workflow run artifacts.

## Optional SQL Server in GitHub Actions

Add repository secrets:
- DB_SERVER
- DB_DATABASE
- DB_USERNAME
- DB_PASSWORD

Add repository variable:
- RUN_DB_TESTS = true

Also set DB_DRIVER to the ODBC driver installed on the runner if needed. Note: the standard GitHub-hosted Ubuntu runner may require an additional Microsoft ODBC driver installation step for SQL Server; configure that before enabling DB tests. For a private SQL Server, use a self-hosted runner with network access rather than exposing the database publicly.

## Before using in a real project

- Confirm the demo site's current selectors and availability; public demo sites can change.
- Use dedicated test accounts only for positive login and checkout scenarios.
- Never run destructive tests or load tests against a public demo without permission.
- Store credentials in environment variables / GitHub secrets.
