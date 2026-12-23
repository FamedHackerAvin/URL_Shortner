# URL Shortener

A small URL shortener built with **FastAPI** and **PostgreSQL**. Send it a long URL, get back a short link, and the short link redirects to the original. Links are stored in Postgres, so they survive restarts.

## Features

- `POST /shorten` creates a short link (shortening the same URL twice returns the same link)
- `GET /{code}` redirects to the original URL
- `GET /health` for a simple health check
- Data integrity enforced in the database: `UNIQUE` constraints on both the URL and the short code
- Code collisions are handled by catching the constraint violation and retrying (up to 5 attempts)
- All queries are parameterized (no string-built SQL)

## Tech stack

Python 3.12 · FastAPI · PostgreSQL 16 · psycopg 3 · python-dotenv

## Project structure

```
url-shortener/
├── app/
│   ├── main.py        # routes and request model
│   ├── db.py          # database access (fetch / insert)
│   └── utils.py       # short code generator
├── schema.sql         # table definition
├── requirements.txt
├── .env.example       # template for your local config
└── README.md
```

## Setup

### 1. Prerequisites

Python 3.12+ and a running PostgreSQL server.

### 2. Clone and install

```bash
git clone <your-repo-url>
cd url-shortener
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Create the database and user

```bash
sudo -u postgres psql
```

```sql
CREATE USER your_user WITH PASSWORD 'your_password';
CREATE DATABASE urlshortener OWNER your_user;
```

### 4. Configure environment

```bash
cp .env.example .env
```

Edit `.env` and set your connection string:

```
DATABASE_URL=postgresql://your_user:your_password@localhost:5432/urlshortener
```

(If your password contains special characters like `@`, `/` or `#`, URL-encode them.)

### 5. Create the table

```bash
psql -h localhost -U your_user -d urlshortener -f schema.sql
```

The script uses `CREATE TABLE IF NOT EXISTS`, so running it twice is harmless.

### 6. Run

```bash
fastapi dev
```

The API runs at http://127.0.0.1:8000, with interactive docs at http://127.0.0.1:8000/docs.

## API

| Method | Path | Description |
| --- | --- | --- |
| POST | `/shorten` | Create (or fetch) a short link |
| GET | `/{code}` | Redirect to the original URL (HTTP 307) |
| GET | `/health` | Returns `{"status": "ok"}` |

**Example**

```bash
curl -X POST http://127.0.0.1:8000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com/some/very/long/path"}'
```

```json
{ "short_url": "http://127.0.0.1:8000/aBcDeFgH" }
```

**Errors**

- `404`: the short code does not exist
- `422`: the request body is not a valid URL
- `503`: a unique code could not be generated after 5 attempts

## Design notes

- **Uniqueness lives in the database.** Checking "is this code free?" in Python can lose a race when two requests arrive together, so the `UNIQUE` constraint on `code` is the real guarantee. On a violation, the app generates a new code and retries a limited number of times, then fails with a 503 instead of looping forever.
- **Parameterized queries** (`%s` placeholders) prevent SQL injection.
- **Sync endpoints (`def`)**: psycopg is a blocking driver, so the endpoints are plain functions that FastAPI runs in a threadpool, instead of blocking the event loop.
- **Config is loaded once at startup** from `.env`, so the app fails fast if `DATABASE_URL` is missing.

## Possible next steps

- Connection pooling (`psycopg_pool`)
- Click counts and a stats endpoint
- SQLAlchemy and Alembic for migrations
- Docker Compose for one-command setup
- Deployment