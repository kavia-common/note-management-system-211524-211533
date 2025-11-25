# note-management-system-211524-211533

Django backend for a simple Notes API with CRUD operations.

## Quick Start
The preview system runs the server automatically on port 3001. API docs are available at `/docs`.

- Health check: `GET /api/health/`

## Notes API
Base path: `/api/notes/`

- `GET /api/notes/` — List notes (paginated). Query params:
  - `page` (int), `page_size` (int, default 10)
  - `q` (str) full-text substring search across title and content
  - Ordered by `-updated_at` by default
- `POST /api/notes/` — Create a note
  - Body (JSON): `{ "title": "My title", "content": "Optional text" }`
  - Returns 201 with created resource
- `GET /api/notes/{id}/` — Retrieve a single note
- `PUT /api/notes/{id}/` — Replace a note (title and content)
- `PATCH /api/notes/{id}/` — Update fields on a note
- `DELETE /api/notes/{id}/` — Delete a note

### Example
Create:
```
POST /api/notes/
Content-Type: application/json

{
  "title": "Meeting notes",
  "content": "Discuss roadmap and timelines."
}
```

List with search:
```
GET /api/notes/?q=roadmap&page=1&page_size=10
```

## Seeding Sample Data
Optionally, run:
```
python manage.py migrate
python manage.py seed_notes
```

This will create a few example notes if the database is empty.

## Development Notes
- Pagination default page size: 10
- CORS is permissive for local development
- Validation: title must not be empty
- OpenAPI/Swagger UI: `/docs`