# Student Management frontend

## Install (from the Frontend folder)
    python -m venv .venv
    .venv\Scripts\activate          # Windows
    source .venv/bin/activate       # macOS / Linux
    pip install -r requirements.txt

## Run (two terminals)
1. Backend, from your backend folder (change `main:app` if yours differs):
   `uvicorn main:app --reload`
2. Frontend, from this folder: `streamlit run app.py`

Open http://localhost:8501. To use another API address, set `API_BASE_URL`.

## Structure
- `app.py`: page setup, styling, navigation, API error display
- `api.py`: every API request, caching, error messages
- `ui.py`: table, student card, form fields, validation
- `views/`: one file per screen (not named `pages/`, which Streamlit treats specially)
- `.streamlit/config.toml`: colours, and hides tracebacks

## Assumptions to check against your backend
- Student fields are `id, name, age, email, course, marks`; IDs are positive integers.
- Age is 1-120 and marks 0-100 (wider if a stored record already exceeds this).
- `GET /students` returns a list, or a list under `students`, `data`, `items` or `results`.
- `page` starts at 1. Sorting and filtering are done by the backend.
- The course dropdown sends the exact stored course name.
- "Recent students" means highest IDs, since there is no created date.
- Duplicate ID/email messages depend on your error `detail` mentioning "exists",
  "registered" or "duplicate". An unhandled database error returns 500 instead.
- Update sends all editable fields. This works with full or partial update schemas.
- The dashboard and course list read every page, which is slow for very large data.
- A 404 from `GET /students` is treated as an empty list.
