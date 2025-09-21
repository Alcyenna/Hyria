# Hyria — AI Recruiting Assistant (Streamlit + FastAPI, Dockerized)

Hyria is a compact, end-to-end demo of an **AI-augmented recruiting workflow**.  
It couples a **Streamlit** frontend (job posts & candidate profiles) with a **FastAPI** backend (documented REST API), packaged via **Docker Compose**, and ships with **tests** for the data import/filter layer plus an optional **CI** recipe.

> **Purpose**
> - Turn a DS prototype (CV parsing, filtering, simple scoring) into a small product.
> - Give recruiters a minimal UI to browse jobs and candidate details (with optional LLM-assisted CV extraction).
> - Provide a clean, portable baseline for interviews/assignments: containerized, tested, and reproducible.

---

## TL;DR — Run it

**Prereqs:** Docker + Docker Compose

```bash
docker compose up -d --build
# Frontend  → http://localhost:8501
# Backend   → http://localhost:8000/docs  (also /redoc, /openapi.json)
The frontend talks to the API via BACKEND_URL=http://backend:8000 (set in docker-compose.yml).

What you can do
Browse job posts and open a candidate space with profile details.

Upload a CV (sample flow) and display extracted fields (skills, years of exp, etc.) via the backend.

Explore the REST API with Swagger UI.

Project layout
bash
Copier le code
hyria/
├─ docker-compose.yml
├─ backend_/                # FastAPI (port 8000)
│  ├─ Dockerfile
│  ├─ main.py / V0.py …     # API routes (see /docs)
│  └─ requirements.txt
└─ frontend_/               # Streamlit (port 8501)
   ├─ Dockerfile
   ├─ requirements.txt
   ├─ pytest.ini
   ├─ app/                  # importable package "app"
   │  ├─ acceuil.py         # entrypoint
   │  ├─ home_status.py
   │  ├─ ui_utils.py
   │  ├─ data_utils.py      # CSV load/filter (tested)
   │  └─ pages/
   │     ├─ postes.py
   │     └─ candidate_profile.py
   └─ tests/
      └─ test_data_utils.py
Tests
Run the tests inside the frontend image (covers the data import/filter layer):

bash
Copier le code
docker compose build frontend
docker compose run --rm frontend pytest -q
Expected: ... [100%] and 1 passed.

CI (optional)
Minimal GitHub Actions workflow (place at .github/workflows/ci.yml) to run the same tests on push/PR:

yaml
Copier le code
name: CI
on: [push, pull_request]
jobs:
  test-frontend:
    runs-on: ubuntu-latest
    defaults: { run: { working-directory: frontend_ } }
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: '3.11' }
      - run: pip install -r requirements.txt pytest
      - run: pytest -q
API & Frontend URLs
Backend: http://localhost:8000/docs, http://localhost:8000/redoc, http://localhost:8000/openapi.json

Frontend: http://localhost:8501

Configuration & Secrets
The app runs locally without secrets.
If you enable LLM features (e.g., LangChain/Mistral CV extraction), provide keys via .env or compose env vars (do not commit secrets).

Publish images (optional)
bash
Copier le code
docker login
docker tag hyria-frontend:latest YOUR_DOCKERHUB/hyria-frontend:latest
docker push YOUR_DOCKERHUB/hyria-frontend:latest

docker tag hyria-backend:latest YOUR_DOCKERHUB/hyria-backend:latest
docker push YOUR_DOCKERHUB/hyria-backend:latest
Deliverables (for the assignment)
Git repo link with:

Streamlit app + FastAPI backend

Docker Compose files

Tests and (optionally) CI workflow

Optional: public Docker image links (DockerHub or other registry)

License
MIT — demo use permitted.
