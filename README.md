# Task Manager API
Production-grade Django REST API built with clean architecture principles, JWT authentication, PostgreSQL, Docker, and DRF best practices.

Designed as an SDE-2 backend assessment implementation with emphasis on scalability, maintainability, and fintech-style security patterns.

---

## Architecture Highlights

- Django + Django REST Framework
- PostgreSQL persistence layer
- JWT Authentication using SimpleJWT
- UUID-based identifiers
- Service layer architecture
- Thin ViewSets
- Object-level permissions
- Dockerized deployment
- Filtering, ordering, pagination
- Automated API tests
- Environment-based configuration

---

## Design Decisions

### UUID Primary Keys

Tasks use UUIDs instead of incremental integers.

Benefits:

- Prevent predictable resource enumeration
- Safer for external APIs
- Better distributed-system compatibility

Example:

```text
fd8440c2-9b93-4428-8db5-f50a773fd463
```

---

### Service Layer Pattern

Business logic intentionally lives outside ViewSets.

Instead of:

```python
views.py → business logic
```

Structure used:

```text
views.py
    ↓
services.py
    ↓
models.py
```

Advantages:

- Thin controllers
- Better testability
- Easier future expansion
- Cleaner separation of concerns

---

### Security Model

All endpoints require:

- JWT Authentication
- Authenticated users only
- Object-level ownership checks

Users:

✅ Can access their own tasks

❌ Cannot access another user's tasks

Cross-user access returns:

```http
403 Forbidden
```

---

## Project Structure

```text
taskmanager/

├── config/
│   ├── settings.py
│   ├── urls.py
│   └── pagination.py
│
├── tasks/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── permissions.py
│   ├── services.py
│   ├── views.py
│   └── tests/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── manage.py
└── README.md
```

---

## Features

### Task CRUD

| Method | Endpoint | Description |
|----------|----------|-------------|
| GET | /api/tasks/ | List tasks |
| POST | /api/tasks/ | Create task |
| GET | /api/tasks/{id}/ | Retrieve |
| PUT | /api/tasks/{id}/ | Update |
| DELETE | /api/tasks/{id}/ | Delete |
| POST | /api/tasks/{id}/complete/ | Mark completed |

---

## Supported Query Features

### Filtering

```http
/api/tasks/?status=TODO
```

```http
/api/tasks/?priority=HIGH
```

```http
/api/tasks/?assigned_to=1
```

---

### Ordering

```http
/api/tasks/?ordering=created_at
```

```http
/api/tasks/?ordering=-due_date
```

---

### Pagination

Default:

```text
20 items/page
```

---

## Authentication

Generate token:

```http
POST /api/auth/token/
```

Refresh token:

```http
POST /api/auth/token/refresh/
```

Example request:

```json
{
   "username":"admin",
   "password":"admin123"
}
```

Response:

```json
{
   "refresh":"...",
   "access":"..."
}
```

Use:

```http
Authorization: Bearer access_token
```

---

# Environment Setup

Create environment file:

```bash
cp .env.example .env
```

Example:

```env
DEBUG=True

SECRET_KEY=replace-this

DATABASE_URL=postgres://postgres:postgres@db:5432/taskmanager
```

---

# Local Development

Create virtual environment:

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Install:

```bash
pip install -r requirements.txt
```

Apply migrations:

```bash
python manage.py makemigrations

python manage.py migrate
```

Create admin:

```bash
python manage.py createsuperuser
```

Run:

```bash
python manage.py runserver
```

---

## Docker Setup

Build:

```bash
docker compose up --build
```

Run migrations:

```bash
docker compose exec web python manage.py migrate
```

Create admin:

```bash
docker compose exec web python manage.py createsuperuser
```

---

## Running Tests

Execute:

```bash
python manage.py test
```

Coverage includes:

- authenticated task creation
- filtering
- custom complete endpoint
- JWT authorization
- 401 unauthorized access
- 403 cross-user access restriction

---

## API Testing

Recommended:

- Thunder Client
- Postman

---

## Future Improvements

If this evolved into production:

- OpenAPI documentation
- Redis caching
- Celery background jobs
- Audit logging
- Soft delete strategy
- Rate limiting
- Structured logging
- CI/CD pipeline
- Kubernetes deployment

---

## Engineering Notes

This implementation intentionally prioritizes:

- security
- clean architecture
- maintainability
- testability
- production readiness

over shortcut implementations.

Built with an SDE-2 / backend production mindset.