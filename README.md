# AI-CRM System

**Desktop Sales & Customer Relationship Management — BCA final-year project**

A Python desktop prototype that brings customer records, sales pipelines, interaction tracking and business analytics into a single workflow. It explores how simple, explainable business rules can support sales decisions.

## Features

| Area | Current implementation |
| --- | --- |
| Customers | Add, search, filter, edit and delete customer records |
| Sales pipeline | Record transactions and track pending, won and lost sales |
| Interactions | Maintain customer interaction history and notes |
| Dashboard | Revenue and sales statistics with Matplotlib charts |
| Business insights | Rule-based lead scoring, illustrative revenue estimates and follow-up suggestions |
| Notifications | In-app reminders for leads and pending sales |
| Authentication | Prototype login screen backed by MySQL |

## Technology

- **Python** — application logic
- **Tkinter / ttkbootstrap** — desktop interface
- **MySQL / mysql-connector-python** — database access
- **Matplotlib** — dashboard visualizations

## Repository structure

```text
main.py              # Application entry point
login.py             # Login screen
dashboard.py         # Dashboard and navigation
customers.py         # Customer management
sales.py             # Sales records and pipeline
interactions.py      # Customer interactions
ai_engine.py         # Rule-based scoring and insights
notifications.py     # Notification management
db_config.py         # Shared environment-based DB configuration
test_connection.py   # Database connection check
requirements.txt     # Python dependencies
```

## Local setup

This repository is a prototype, not a packaged production-ready application. You need Python 3, Tkinter, a local MySQL server and the project's existing CRM database schema. **The original database schema and sample data are not included in this repository yet.** A fresh MySQL database alone will not be enough to demonstrate the full interface.

Clone the repository and install dependencies:

```bash
git clone https://github.com/Terrortany/AI-CRM-System.git
cd AI-CRM-System
python -m venv .venv
# Activate your virtual environment, then:
python -m pip install -r requirements.txt
```

Set your own local database credentials as environment variables before launching. For example, in Windows PowerShell:

```powershell
$env:CRM_DB_HOST = "localhost"
$env:CRM_DB_PORT = "3306"
$env:CRM_DB_NAME = "crm_db"
$env:CRM_DB_USER = "your_local_crm_user"
$env:CRM_DB_PASSWORD = "<your local database password>"
python test_connection.py
python main.py
```

On macOS/Linux, use `export` to set the same variables. Prefer a dedicated database user with permissions only for the CRM database. Never commit real credentials.

## Scope and next improvements

- The insights module uses heuristic rules and illustrative estimates; it does not train a machine-learning model or call an LLM. Some estimates use random values and should not be used as business forecasts.
- Database setup needs a reproducible schema and synthetic demo data.
- Login is for a learning prototype and requires secure password hashing before any real deployment.
- Add automated tests and screenshots after a complete local demonstration.

## Author

[Tanmay Gupta](https://github.com/Terrortany) · BCA, Chandigarh University

This project is part of my portfolio in business software, data-driven workflows and applied AI.
