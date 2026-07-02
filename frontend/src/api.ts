import type { CompareResponse, PlanResponse, StravaStatus } from "./types";

export const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

async function getJson<T>(path: string): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, { credentials: "include" });
  if (!response.ok) {
    throw new Error(`${path} failed: ${response.status}`);
  }
  return response.json() as Promise<T>;
}

export function fetchPlan(): Promise<PlanResponse> {
  return getJson<PlanResponse>("/api/plan");
}

export function fetchStravaStatus(): Promise<StravaStatus> {
  return getJson<StravaStatus>("/api/strava/status");
}

export function fetchStravaCompare(): Promise<CompareResponse> {
  return getJson<CompareResponse>("/api/strava/compare");
}

export function stravaAuthorizeUrl(): string {
  return `${API_BASE}/api/strava/authorize`;
}

export async function stravaLogout(): Promise<void> {
  const response = await fetch(`${API_BASE}/api/strava/logout`, {
    method: "POST",
    credentials: "include",
  });
  if (!response.ok) {
    throw new Error(`logout failed: ${response.status}`);
  }
}
