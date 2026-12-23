# TaskFlowAPI

Secure multi-user REST API for task management,
developed as an engineering cybersecurity project.

## Project Overview

TaskFlowAPI combines backend development and API security
principles to provide authenticated task management.

## Technologies

- Python 3.11
- FastAPI
- PostgreSQL
- SQLAlchemy
- JWT Authentication
- Pydantic
- SlowAPI
- Docker and Docker Compose
- Pytest
- Git and GitHub

## Features

- User registration and authentication
- JWT-based access control
- User profile management
- Task creation, reading, updating and deletion
- Request validation
- Login rate limiting
- Database health monitoring
- Automated testing
- Containerized deployment

## Architecture

Client / Swagger UI
        |
    FastAPI
        |
    SQLAlchemy
        |
    PostgreSQL

## Security Measures

- JWT authentication
- Protected API endpoints
- Input validation
- Login rate limiting: 5 requests per minute
- HTTP 429 response when the limit is exceeded
- Environment variables for sensitive configuration
- Git exclusion of the .env file
- Local-only database port exposure

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | API health |
| GET | /health/db | Database health |
| POST | /register | Register a user |
| POST | /login | Authenticate a user |
| GET | /me | User profile |
| GET | /tasks | List tasks |
| POST | /tasks | Create a task |
| GET | /tasks/{task_id} | Read a task |
| PATCH | /tasks/{task_id} | Update a task |
| DELETE | /tasks/{task_id} | Delete a task |

## Installation

Clone the repository:

```bash
git clone https://github.com/kenza-azamihassani/TaskFlowAPI.git
cd TaskFlowAPI
```

Create a .env file using .env.example.
Replace placeholder values with strong secrets.

Start the application:

```bash
docker compose up -d --build
```

## API Documentation

Swagger UI:
http://localhost:8001/docs

API health:
http://localhost:8001/health

Database health:
http://localhost:8001/health/db

## Testing

Run the automated tests in the configured
Python environment with PostgreSQL running:

```bash
python -m pytest -v
```

Latest local test results:

- 5 tests passed
- 0 failures
- 1 dependency deprecation warning

## Security Scope

This academic project addresses selected OWASP API
Security risks, particularly authentication, input
validation and unrestricted resource consumption.

It is a learning project and has not undergone
a complete production security audit.

## Author

**Kenza Azami Hassani**

Engineering Student
Digital Development and Cybersecurity

Academic Project - 2026/2027
## OWASP API Security

| Risk | Security control |
|---|---|
| Broken Object Level Authorization | Ownership verification |
| Broken Authentication | JWT expiration and password hashing |
| Security Misconfiguration | Swagger disabled in production |
| Unrestricted Resource Consumption | Login rate limiting |

Access tokens expire after 30 minutes.
Sensitive configuration is stored in environment variables.
API documentation is available in development mode only.
