# SimpleDocker

It's a small projects aimed at learning docker with a API and database services

## Technologies

Python 3.14, 
Flask 3.1
PostgreSQL
Docker
Docker Compose

## Project structure

```
app.py             Flask app, DB setup and the `/` route
templates/         Jinja templates (index.html)
requirements.txt   Python dependencies
Dockerfile         Image for the web service
compose.yaml       web + PostgreSQL services
.env.example       Template for required environment variables
```

## Configuration

Copy `.env.example` to `.env` and fill in the values:

| Variable      | Description                                              |
|---------------|----------------------------------------------------------|
| `DB_NAME`     | Database name                                            |
| `DB_USER`     | Database user                                            |
| `DB_PASSWORD` | Database password                                        |
| `DB_HOST`     | Database host (set to `db` automatically in Compose)     |
| `DB_PORT`     | Database port (host port exposed by Compose on localhost)|

## Run with Docker Compose

```sh
cp .env.example .env   # then edit the values
docker compose up --build
```

The app is available at http://localhost:5000. PostgreSQL is exposed on `127.0.0.1:$DB_PORT` and its data persists in the `pgdata` volume.

## Run locally (without Docker)

Requires a running PostgreSQL instance.

```sh
python -m venv venv
venv\Scripts\activate          # Windows (source venv/bin/activate on Linux/macOS)
pip install -r requirements.txt
# set DB_* variables in your environment, then:
flask --app app run --debug
```

## Notes

- The container runs Flask in debug mode (`flask run --debug`), which is meant for development only.
- Tables are created and seeded at import time in `app.py`.
