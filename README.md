# TaskFlow API

A small, focused REST API for managing tasks and projects. Built with FastAPI and SQLite, designed to run anywhere with minimal setup.

## Features

- Create, read, update, and delete tasks
- Organize tasks under projects
- Filter tasks by status and priority
- Pagination on list endpoints
- Automatic OpenAPI documentation
- Health check endpoint for uptime monitoring

## Requirements

- Python 3.10 or newer

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Running

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`. Interactive docs at `/docs`.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Service health check |
| GET | `/projects` | List all projects |
| POST | `/projects` | Create a project |
| GET | `/projects/{id}` | Get one project |
| DELETE | `/projects/{id}` | Delete a project |
| GET | `/tasks` | List tasks with filters |
| POST | `/tasks` | Create a task |
| PATCH | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

## Example

```bash
curl -X POST http://127.0.0.1:8000/projects \
  -H "Content-Type: application/json" \
  -d '{"name": "Website Redesign", "description": "Q3 marketing site"}'
```

## Tests

```bash
pytest
```

## License

MIT