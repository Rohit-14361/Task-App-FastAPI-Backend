
# FastAPI Task Management API

A RESTful Task Management API built using FastAPI and PostgreSQL with JWT-based Authentication and Authorization.

## Features

- User Registration and Login
- JWT-based Authentication using PyJWT
- User-level Authorization
- Create Tasks
- Get All Tasks (Only Logged-in User's Tasks)
- Get Task by ID
- Update Own Tasks
- Delete Own Tasks
- Password Hashing
- Database Management using SQLAlchemy
- Database Migrations using Alembic
- Request and Response Validation using Pydantic
- PostgreSQL Database Integration

## Tech Stack

- Python
- FastAPI
- Pydantic
- SQLAlchemy
- Alembic
- PostgreSQL
- PyJWT

## Authentication & Authorization

The application uses JWT tokens for secure authentication.

- Users can register and log in.
- Protected endpoints require a valid JWT token.
- Each user can access only their own tasks.
- Users can create, view, update, and delete their own tasks.
- Users cannot access or modify tasks belonging to other users.

Task ownership is validated using the authenticated user's ID.

## Installation & Setup

### 1. Clone Repository

```bash
git clone <repository-url>
cd <project-folder>
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

Activate virtual environment:

Windows:
```bash
.venv\Scripts\activate
```

Linux / macOS:
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory.

```env
DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/task_db
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Configure these values according to your application.

### 5. Run Database Migrations

```bash
alembic upgrade head
```

### 6. Start FastAPI Server

```bash
uvicorn main:app --reload
```


## API Documentation

After starting the server, access:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Database Migrations

Create a new migration:

```bash
alembic revision --autogenerate -m "migration_message"
```

Apply migrations:

```bash
alembic upgrade head
```

Rollback migration:

```bash
alembic downgrade -1
```

## Security

- JWT-based authentication
- Password hashing
- Protected API routes
- User-specific task access
- Server-side ownership validation
- Environment variables for sensitive credentials

## License

This project is open-source and available for learning and development purposes.
