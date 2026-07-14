# Task API

A small in-memory to-do list API built with **Python + FastAPI**, for the FlyRank Internship Backend Track — Week 2, Assignment A1.

Data lives only in memory — it resets every time the server restarts (see "The mortality experiment" below).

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

## Example

```bash
$ curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Buy milk"}'
HTTP/1.1 201 Created
content-type: application/json

{"id":4,"title":"Buy milk","done":false}
```

## Swagger UI

Screenshot: *(add yours here after running `uvicorn main:app --reload` and opening `/docs`)*.

## The mortality experiment

Create a few tasks, restart the server (`Ctrl+C` then `uvicorn main:app --reload` again), then `GET /tasks`.

*(Fill in after you run it: you'll see only the 3 seed tasks — everything you created is gone, because the task list is a Python variable that only exists while the process is running. This is exactly why Week 3 introduces a database: memory dies with the process, a database doesn't.)*

## AI vs me

*(Optional Stage 7 — do this yourself: write your own prompt from memory asking an AI to build this same API, generate its version into an `ai-version/` folder, run your Stage 4 curl checkpoints against it, `git diff --no-index` the two, and note at least 3 concrete differences here — what it did better, what it got wrong, what your prompt forgot to specify.)*

## Notes on this build

- Lane: Python / FastAPI (Swagger UI comes free at `/docs`, no extra setup).
- Validation: `POST`/`PUT` reject a missing or empty `title` with `400` and a JSON `{"error": ...}`-style detail.
- Extras implemented: filtering (`?done=`), search (`?search=`), `/stats`, `/reset`.
- Not yet done (needs you): push to a public GitHub repo with ≥6 commits (one per stage), paste a real `curl -i` output and Swagger screenshot above, and do Stage 7 (AI rematch) if you want the bonus.
