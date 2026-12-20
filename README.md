# Expense Tracker API

A personal expense tracker API built with FastAPI. Users can register, log in, and manage their own income and expense records. Every transaction belongs to the user who created it, and one user cannot see or touch another user's transactions.

Data is stored in PostgreSQL through SQLAlchemy.

Live API: https://expense-tracker-api-iq4v.onrender.com

Interactive docs: https://expense-tracker-api-iq4v.onrender.com/docs

## Features

- Register and log in with JWT authentication
- Create, read, update, and delete transactions
- Each user only sees their own transactions
- Filter transactions by type, category, and amount range
- Input validation with Pydantic (amount must be positive, type must be income or expense)
- Pytest tests for the main transaction routes

## Endpoints

Auth

- `POST /auth/register` register a new user
- `POST /auth/login` log in and get a JWT access token

Transactions (all need a Bearer token)

- `POST /transactions` create a transaction
- `GET /transactions` get all of your transactions
- `GET /transactions/filter` filter your transactions
- `GET /transactions/{id}` get one transaction
- `PUT /transactions/{id}` update a transaction
- `DELETE /transactions/{id}` delete a transaction

Filter example:

```
/transactions/filter?type=expense&category=Food&minimum_amount=100&maximum_amount=5000
```

## Tech

FastAPI, SQLAlchemy, PostgreSQL, python-jose for JWT, bcrypt for password hashing, Pydantic for validation, Pytest for testing.

## Setup

1. Clone the repo and go into the folder.
2. Create a virtual environment and activate it.
3. Install the requirements:

   ```
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and fill in your own values:

   ```
   DATABASE_URL=postgresql://username:password@host:5432/database_name
   SECRET_KEY=your_secret_key_here
   ```

5. Run the app:

   ```
   uvicorn main:app --reload
   ```

Open `http://127.0.0.1:8000/docs` to try the endpoints. Register, log in, click Authorize, paste the token, and the protected routes will work.

## Tests

The tests use an in-memory SQLite database so you do not need PostgreSQL to run them.

```
pytest
```

## Deployment (Render)

1. Create an online PostgreSQL database (Render, Neon, or Supabase all work) and copy its connection URL.
2. Push this project to GitHub.
3. On Render, create a new Web Service from the repo.
4. Set the environment variables `DATABASE_URL` and `SECRET_KEY`.
5. Build command:

   ```
   pip install -r requirements.txt
   ```

6. Start command:

   ```
   uvicorn main:app --host 0.0.0.0 --port $PORT
   ```
