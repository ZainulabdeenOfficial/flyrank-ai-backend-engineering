# Week 2 — A2 Service with Postgres

## Architecture

```
Client → Routes → Service → Repository (InMemory | Postgres)
```

The app uses a **strict layered architecture** where each layer depends only on the one below it:

| Layer         | File                        | Responsibility                |
| ------------- | --------------------------- | ----------------------------- |
| **Routes**    | `app/routes.py`             | HTTP handling, status codes   |
| **Service**   | `app/service.py`            | Business logic                |
| **Repository**| `app/repository.py`         | Abstract interface            |
| **Memory**    | `app/repository.py`         | In-memory implementation      |
| **Postgres**  | `app/postgres_repo.py`      | Postgres implementation       |

Both `InMemoryItemRepository` and `PostgresItemRepository` implement the same `ItemRepository` interface.  
**Service and routes are never touched when switching storage.** The only change is `USE_POSTGRES=true/false` in `.env`.

---

## Running

### Full stack (recommended)

```bash
docker compose up --build
```

- **Postgres** — container `db` on port 5432 with a persistent volume
- **App** — container `app` on port 8000, FastAPI

### Local dev (without Docker)

```bash
pip install -r requirements.txt
# Start Postgres on localhost:5432, run init.sql
cp .env.example .env         # edit as needed
uvicorn app.main:app --reload
```

---

## API

| Method   | Path             | Description     |
| -------- | ---------------- | --------------- |
| `GET`    | `/items`         | List all items  |
| `POST`   | `/items`         | Create an item  |
| `GET`    | `/items/{id}`    | Get one item    |
| `PUT`    | `/items/{id}`    | Update an item  |
| `DELETE` | `/items/{id}`    | Delete an item  |

All endpoints are documented at `/docs` (Swagger UI).

---

## Proving Persistence

1. Start the stack:
   ```bash
   docker compose up --build
   ```

2. Create an item:
   ```bash
   curl -s -X POST http://localhost:8000/items \
     -H "Content-Type: application/json" \
     -d '{"name":"persistence-test","description":"should survive restart"}'
   ```

3. Verify it exists:
   ```bash
   curl -s http://localhost:8000/items
   ```

4. Restart the stack (kills both containers):
   ```bash
   docker compose down
   docker compose up
   ```

5. Confirm data survived:
   ```bash
   curl -s http://localhost:8000/items
   # → the same item is still returned
   ```

Persistence works because `postgres_data` volume is mapped to `/var/lib/postgresql/data` inside the Postgres container, and Docker volumes outlive containers.

---

## Swapping Storage

| Mode        | `.env` value     | Repository used          |
| ----------- | ---------------- | ------------------------ |
| In-memory   | `USE_POSTGRES=false` | `InMemoryItemRepository` |
| Postgres    | `USE_POSTGRES=true`  | `PostgresItemRepository` |

No code changes — the switch is purely config-driven.
