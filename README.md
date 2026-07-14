# Task API

A small in-memory to-do list API built with **Python + FastAPI** — FlyRank Internship, Backend Track, Week 2, Assignment A1.


## Run it

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

Server starts at `http://localhost:8000`. Interactive Swagger docs at `http://localhost:8000/docs`.

## Endpoints

| Method | Path | Meaning | Success | Errors |
|---|---|---|---|---|
| GET | `/` | API description | 200 | — |
| GET | `/health` | Health check | 200 | — |
| GET | `/tasks` | List all tasks (supports `?done=true` and `?search=milk`) | 200 | — |
| GET | `/tasks/{id}` | Get one task | 200 | 404 unknown id |
| POST | `/tasks` | Create a task (`{"title": "..."}`) | 201 | 400 missing/empty title |
| PUT | `/tasks/{id}` | Update a task's `title` and/or `done` | 200 | 400 empty body, 404 unknown id |
| DELETE | `/tasks/{id}` | Delete a task | 204 | 404 unknown id |
| GET | `/stats` | `{ "total", "done", "open" }` | 200 | — |
| POST | `/reset` | Restore the 3 seed tasks | 200 | — |

Every error comes back as JSON with a `detail` field, e.g. `{"detail": "Task 99 not found"}` — that's FastAPI's default error shape, and it's what you'll see if you fire a bad request at any endpoint above.

## Example (real curl output)

```bash
$ curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Buy milk"}'
HTTP/1.1 201 Created
content-type: application/json

{"id":4,"title":"Buy milk","done":false}
```

```bash
$ curl -i http://localhost:8000/tasks/99
HTTP/1.1 404 Not Found
content-type: application/json

{"detail":"Task 99 not found"}
```

```bash
$ curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{}'
HTTP/1.1 400 Bad Request
content-type: application/json

{"detail":"title is required and cannot be empty"}
```

## Swagger UI

*(TODO: run `uvicorn main:app --reload`, open `http://localhost:8000/docs`, run the full CRUD cycle with "Try it out", and drop your screenshot here before you push. This is a required checkpoint — don't skip it.)*

## Notes on this build

- Lane: Python / FastAPI (Swagger UI comes free at `/docs`, no extra setup).
- Validation: `POST`/`PUT` reject a missing or empty `title` with `400`.
- Extras implemented beyond the core spec: filtering (`?done=`), search (`?search=`), `/stats`, `/reset`.
- Known gap: the assignment's checkpoint examples show errors as `{"error": "..."}`; this build uses FastAPI's default `{"detail": "..."}` shape instead. Functionally equivalent, but worth knowing if you're comparing against the spec literally.

---
Gabriel Tembra Gomes de Oliveira — FlyRank Internship, Backend Track