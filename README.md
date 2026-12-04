# CampusEventHub (CSE 3206 - Software Engineering Sessional)

A modular Campus Event & Registration Management System built with **Python (FastAPI)**, **SQLite**, **PyTest**, and **Swagger/OpenAPI 3.0**.

## Functional Modules
1. **Authentication & Role Management** (`app/auth_module.py`)
2. **Event Management CRUD** (`app/event_module.py`)
3. **Registration & Ticketing Facade** (`app/registration_facade.py`)
4. **Notification Service Strategy** (`app/notification_strategy.py`)
5. **Attendance Analytics & Reporting** (`app/analytics_module.py`)

## Design Patterns Used
- **Singleton (Creational):** `DatabaseManager` in `app/database.py`
- **Facade (Structural):** `EventRegistrationFacade` in `app/registration_facade.py`
- **Strategy (Behavioral):** `NotificationStrategy` (`EmailNotification`, `SMSNotification`) in `app/notification_strategy.py`

## How to Run Locally
```bash
pip install fastapi uvicorn pytest pytest-cov httpx
pytest --cov=app
uvicorn app.main:app --reload