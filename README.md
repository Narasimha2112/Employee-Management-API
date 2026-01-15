# 🧩 Habot Employee Management API

A fully RESTful Employee CRUD API built using **Django REST Framework** for the HabotConnect Backend Hiring Assignment.

---

## ✨ Features
- JWT Authentication (access + refresh tokens)
- CRUD for Employee model
- Unique email validation + error handling
- Pagination (10 per page)
- Filtering by department & role
- Proper REST HTTP status codes
- Swagger & Redoc API documentation
- Unit test coverage

---

## 🏗️ Tech Stack
| Layer | Tool |
|------|------|
| Language | Python 3.x |
| Framework | Django, Django REST Framework |
| Auth | SimpleJWT |
| Documentation | drf-spectacular (Swagger / Redoc) |
| Database | SQLite (default) |

---

## 📂 Project Structure
```

habot_api/
│
├── habot_api/            # Project config
├── employees/            # App: models, views, tests, serializers
├── requirements.txt
└── manage.py

````

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository
```bash
git clone <your-repo-url>
cd habot_api
````

### 2️⃣ Create & Activate Virtual Environment

```bash
python -m venv venv
venv/Scripts/activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run Migrations

```bash
python manage.py migrate
```

### 5️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

### 6️⃣ Start Server

```bash
python manage.py runserver
```

API runs at:
👉 `http://127.0.0.1:8000/`

---

## 🔐 Authentication

### Generate Token

```http
POST /api/token/
```

Request body:

```json
{
  "username": "yourname",
  "password": "yourpassword"
}
```

Add token to all requests:

```
Authorization: Bearer <access_token>
```

---

## 📌 Employee API Endpoints

| Method | Endpoint                        | Description                |
| ------ | ------------------------------- | -------------------------- |
| POST   | `/api/employees/`               | Create new employee        |
| GET    | `/api/employees/`               | List employees (paginated) |
| GET    | `/api/employees/?department=HR` | Filter employees           |
| GET    | `/api/employees/{id}/`          | Get one employee           |
| PUT    | `/api/employees/{id}/`          | Update employee            |
| DELETE | `/api/employees/{id}/`          | Delete employee            |

### 🔍 Filtering Options

```
/api/employees/?department=HR
/api/employees/?role=Developer
/api/employees/?department=Engineering&role=Manager
```

---

## 📑 API Documentation

Swagger UI
👉 `/api/docs/swagger/`

Redoc UI
👉 `/api/docs/redoc/`

Schema
👉 `/api/schema/`

---

## 🧪 Running Tests

```bash
python manage.py test
```


## 📌 Summary

This project demonstrates:

* End-to-end API development
* REST best practices
* Validation, auth, pagination & filtering
* Swagger docs + testing

Built with ❤️ as part of the Habot backend hiring challenge.

---

## 👨‍💻 Author

Venkat — Python Backend Developer

```
