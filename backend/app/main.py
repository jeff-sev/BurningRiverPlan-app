from __future__ import annotations

import secrets

import httpx
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from starlette.middleware.sessions import SessionMiddleware

from plan_data import RACE_DAY_RULES, TYPE_CONFIG, WEEKS

from . import config, strava
from .compare import compare_weeks, plan_date_bounds

app = FastAPI(title="Burning River Plan API")

app.add_middleware(SessionMiddleware, secret_key=config.SESSION_SECRET, same_site="lax")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[config.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/plan")
def get_plan() -> dict:
    return {"weeks": WEEKS, "type_config": TYPE_CONFIG, "race_day_rules": RACE_DAY_RULES}


@app.get("/api/strava/status")
def strava_status(request: Request) -> dict:
    tokens = request.session.get("strava_tokens")
    athlete = request.session.get("strava_athlete")
    return {"connected": tokens is not None, "athlete": athlete}


@app.get("/api/strava/authorize")
def strava_authorize(request: Request) -> RedirectResponse:
    if not config.STRAVA_CLIENT_ID or not config.STRAVA_CLIENT_SECRET:
        raise HTTPException(500, "Strava client id/secret are not configured on the server")

    state = secrets.token_urlsafe(16)
    request.session["strava_oauth_state"] = state
    return RedirectResponse(strava.build_authorize_url(state))


@app.get("/api/strava/callback")
async def strava_callback(request: Request, code: str | None = None, state: str | None = None, error: str | None = None) -> RedirectResponse:
    if error:
        return RedirectResponse(f"{config.FRONTEND_URL}/?strava_error={error}")

    expected_state = request.session.pop("strava_oauth_state", None)
    if not code or not state or state != expected_state:
        return RedirectResponse(f"{config.FRONTEND_URL}/?strava_error=invalid_state")

    try:
        token_data = await strava.exchange_code_for_token(code)
    except httpx.HTTPStatusError:
        return RedirectResponse(f"{config.FRONTEND_URL}/?strava_error=token_exchange_failed")

    request.session["strava_tokens"] = {
        "access_token": token_data["access_token"],
        "refresh_token": token_data["refresh_token"],
        "expires_at": token_data["expires_at"],
    }
    athlete = token_data.get("athlete") or {}
    request.session["strava_athlete"] = {
        "id": athlete.get("id"),
        "firstname": athlete.get("firstname"),
        "lastname": athlete.get("lastname"),
        "profile": athlete.get("profile"),
    }
    return RedirectResponse(f"{config.FRONTEND_URL}/?strava=connected")


@app.post("/api/strava/logout")
def strava_logout(request: Request) -> dict:
    request.session.pop("strava_tokens", None)
    request.session.pop("strava_athlete", None)
    return {"connected": False}


async def _authed_tokens(request: Request) -> dict:
    tokens = request.session.get("strava_tokens")
    if not tokens:
        raise HTTPException(401, "Not connected to Strava")

    tokens = await strava.ensure_fresh_tokens(tokens)
    request.session["strava_tokens"] = tokens
    return tokens


@app.get("/api/strava/compare")
async def strava_compare(request: Request) -> dict:
    tokens = await _authed_tokens(request)
    after, before = plan_date_bounds(WEEKS)

    try:
        activities = await strava.list_activities(tokens["access_token"], after=after, before=before)
    except httpx.HTTPStatusError as exc:
        raise HTTPException(exc.response.status_code, "Failed to fetch Strava activities") from exc

    return {"weeks": compare_weeks(WEEKS, activities)}
