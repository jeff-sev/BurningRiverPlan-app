import { useState } from "react";
import { fetchStravaCompare, stravaAuthorizeUrl, stravaLogout } from "../api";
import type { StravaStatus, WeekComparison } from "../types";

interface Props {
  status: StravaStatus;
  onStatusChange: (status: StravaStatus) => void;
}

export function StravaPanel({ status, onStatusChange }: Props) {
  const [weeks, setWeeks] = useState<WeekComparison[] | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const loadComparison = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await fetchStravaCompare();
      setWeeks(data.weeks);
    } catch {
      setError("Couldn't load Strava activities. Try reconnecting.");
    } finally {
      setLoading(false);
    }
  };

  const disconnect = async () => {
    await stravaLogout();
    setWeeks(null);
    onStatusChange({ connected: false, athlete: null });
  };

  if (!status.connected) {
    return (
      <div className="strava-card">
        <div className="eyebrow" style={{ marginBottom: 10 }}>
          Strava
        </div>
        <p className="rule-text">Connect Strava to compare your actual mileage against this plan.</p>
        <a className="strava-connect-btn" href={stravaAuthorizeUrl()}>
          Connect with Strava
        </a>
      </div>
    );
  }

  const maxScale = weeks
    ? Math.max(1, ...weeks.map((w) => Math.max(w.planned_high_miles ?? 0, w.actual_miles)))
    : 1;

  return (
    <div className="strava-card">
      <div className="strava-card-header">
        <div className="eyebrow">Strava</div>
        <button type="button" className="link-btn" onClick={disconnect}>
          Disconnect
        </button>
      </div>
      <p className="rule-text">
        Connected as {status.athlete?.firstname} {status.athlete?.lastname}.
      </p>

      {!weeks && (
        <button type="button" className="strava-connect-btn" onClick={loadComparison} disabled={loading}>
          {loading ? "Loading…" : "Compare to plan"}
        </button>
      )}
      {error && <p className="strava-error">{error}</p>}

      {weeks && (
        <div className="compare-list">
          {weeks.map((week) => {
            const plannedLow = week.planned_low_miles ?? 0;
            const plannedHigh = week.planned_high_miles ?? plannedLow;
            const overPlan = week.actual_miles > plannedHigh;
            return (
              <div className="compare-row" key={week.number}>
                <div className="compare-row-header">
                  <span>
                    WK {week.number} · {week.title}
                  </span>
                  <span className={overPlan ? "compare-over" : ""}>
                    {week.actual_miles} mi actual / {week.planned_low_miles ?? "—"}–{week.planned_high_miles ?? "—"} mi planned
                  </span>
                </div>
                <div className="compare-track">
                  <div
                    className="compare-planned"
                    style={{
                      left: `${(plannedLow / maxScale) * 100}%`,
                      width: `${((plannedHigh - plannedLow) / maxScale) * 100}%`,
                    }}
                  />
                  <div
                    className={`compare-actual ${overPlan ? "compare-actual--over" : ""}`}
                    style={{ width: `${(Math.min(week.actual_miles, maxScale) / maxScale) * 100}%` }}
                  />
                </div>
                <div className="compare-meta">
                  {week.activity_count} run{week.activity_count === 1 ? "" : "s"} logged
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
