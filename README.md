# Burning River 50M Race Plan

The 6-week race plan is available in two forms that share the same data
(`plan_data.py`):

- **Streamlit app** (`streamlit_app.py`) — the original single-file version.
- **React frontend + FastAPI backend** (`frontend/` + `backend/`) — a
  standalone web app that also lets you connect Strava and compare your
  actual mileage against the plan, week by week.

## Streamlit app

1. Install the requirements

   ```
   $ pip install -r requirements.txt
   ```

2. Run the app

   ```
   $ streamlit run streamlit_app.py
   ```

## React + FastAPI app

### Backend (FastAPI)

```
$ pip install -r backend/requirements.txt
$ cp backend/.env.example backend/.env   # fill in Strava credentials, see below
$ uvicorn backend.app.main:app --reload --port 8000
```

Run `uvicorn` from the repository root so `backend/app/main.py` can import
the shared `plan_data.py`.

### Frontend (React + Vite)

```
$ cd frontend
$ npm install
$ cp .env.example .env   # defaults to http://localhost:8000, edit if needed
$ npm run dev
```

Then open http://localhost:5173. The plan itself works with no further
setup — Strava is optional.

### Connecting Strava

The mileage comparison needs a Strava API application so the backend can
do the OAuth handshake on your behalf:

1. Create an app at https://www.strava.com/settings/api.
2. Set the "Authorization Callback Domain" to `localhost` for local dev.
3. Copy the Client ID/Secret into `backend/.env` as `STRAVA_CLIENT_ID` /
   `STRAVA_CLIENT_SECRET`.
4. Generate a `SESSION_SECRET` (used to sign the session cookie that holds
   your Strava tokens):
   ```
   $ python3 -c "import secrets; print(secrets.token_hex(32))"
   ```
5. Restart the backend, then click "Connect with Strava" in the app.

For a production deployment, set `STRAVA_REDIRECT_URI` and `FRONTEND_URL`
to your real domains, and serve the backend over HTTPS with the session
cookie's `same_site`/`secure` settings adjusted for a cross-site setup
(see `backend/app/main.py`).
