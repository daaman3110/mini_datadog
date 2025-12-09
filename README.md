# Mini Datadog 

A lightweight log ingestion and monitoring API built using **Django** and **Django REST Framework**. This project acts like a mini version of real-world logging tools such as Datadog or Logflare, where external services can send logs and you can view them through an API.

---

## Features

- Accept logs via REST API (POST)
- Store logs in database
- Retrieve logs via API (GET)
- Timestamped log entries
- Built with clean and beginner-friendly architecture

---

## Tech Stack

- Python
- Django
- Django REST Framework (DRF)
- SQLite (for development)

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/mini-datadog.git
cd mini-datadog
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # For Linux/Mac
# For Windows:
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install django djangorestframework
```

### 4. Run migrations

```bash
python manage.py migrate
```

### 5. Start the server

```bash
python manage.py runserver
```

---

## API Usage

### Create a log

```bash
curl -X POST http://127.0.0.1:8000/api/logs/ \
  -H "Content-Type: application/json" \
  -d '{"service":"auth","level":"INFO","message":"User logged in"}'
```

### Get all logs

```bash
curl http://127.0.0.1:8000/api/logs/
```

### Sample Response

```json
[
  {
    "id": 1,
    "service": "auth",
    "level": "INFO",
    "message": "User logged in",
    "timestamp": "2025-12-09T13:44:24Z"
  }
]
```

---

## Why This Project?

This project was built to strengthen backend engineering concepts such as:

- Django Models & ORM
- REST APIs
- Debugging real-world issues
- Request/Response lifecycle

---




