# Playwright Python Test Automation Framework

Test automation framework created with Python, Playwright and Pytest.

The project demonstrates UI test automation using the Page Object Model,
test parametrization, reusable fixtures and CI execution with GitHub Actions.

The project also includes an AI agent configuration that can analyze the
existing framework, create new tests, execute them and help diagnose failures.

---

## 🚀 Tech Stack

- Python 3.11
- Playwright
- Pytest
- Page Object Model
- Git
- GitHub Actions
- VS Code + GitHub Copilot Agent

---

## 📁 Project Structure

```text
playwright-python-test-automation-cv/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── test_data/
│
├── AGENTS.md
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md