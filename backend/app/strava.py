"""Thin async wrapper around the Strava OAuth + REST API."""

from __future__ import annotations

import time
from typing import Any
from urllib.parse import urlencode

import httpx

from . import config

STRAVA_SCOPE = "activity:read_all"


def build_authorize_url(state: str) -> str:
    params = {
        "client_id": config.STRAVA_CLIENT_ID,
        "redirect_uri": config.STRAVA_REDIRECT_URI,
        "response_type": "code",
        "approval_prompt": "auto",
        "scope": STRAVA_SCOPE,
        "state": state,
    }
    return f"{config.STRAVA_AUTHORIZE_URL}?{urlencode(params)}"


async def exchange_code_for_token(code: str) -> dict[str, Any]:
    async with httpx.AsyncClient(timeout=15) as client:
        response = await client.post(
            config.STRAVA_TOKEN_URL,
            data={
                "client_id": config.STRAVA_CLIENT_ID,
                "client_secret": config.STRAVA_CLIENT_SECRET,
                "code": code,
                "grant_type": "authorization_code",
            },
        )
        response.raise_for_status()
        return response.json()


async def refresh_access_token(refresh_token: str) -> dict[str, Any]:
    async with httpx.AsyncClient(timeout=15) as client:
        response = await client.post(
            config.STRAVA_TOKEN_URL,
            data={
                "client_id": config.STRAVA_CLIENT_ID,
                "client_secret": config.STRAVA_CLIENT_SECRET,
                "refresh_token": refresh_token,
                "grant_type": "refresh_token",
            },
        )
        response.raise_for_status()
        return response.json()


async def ensure_fresh_tokens(tokens: dict[str, Any]) -> dict[str, Any]:
    """Refresh the access token if it has expired (or is close to it)."""
    if tokens.get("expires_at", 0) > time.time() + 60:
        return tokens

    refreshed = await refresh_access_token(tokens["refresh_token"])
    return {
        **tokens,
        "access_token": refreshed["access_token"],
        "refresh_token": refreshed["refresh_token"],
        "expires_at": refreshed["expires_at"],
    }


async def list_activities(
    access_token: str, *, after: int, before: int, per_page: int = 200
) -> list[dict[str, Any]]:
    """Fetch every activity in [after, before) (unix timestamps), paginated."""
    activities: list[dict[str, Any]] = []
    page = 1

    async with httpx.AsyncClient(timeout=15) as client:
        while True:
            response = await client.get(
                f"{config.STRAVA_API_BASE}/athlete/activities",
                headers={"Authorization": f"Bearer {access_token}"},
                params={"after": after, "before": before, "page": page, "per_page": per_page},
            )
            response.raise_for_status()
            batch = response.json()
            activities.extend(batch)
            if len(batch) < per_page:
                break
            page += 1

    return activities
