import { useEffect, useState } from "react";
import { fetchPlan, fetchStravaStatus } from "./api";
import { DayCard } from "./components/DayCard";
import { Header } from "./components/Header";
import { Legend } from "./components/Legend";
import { RaceRules } from "./components/RaceRules";
import { StravaPanel } from "./components/StravaPanel";
import { WeekSelector } from "./components/WeekSelector";
import { WeekSummary } from "./components/WeekSummary";
import type { PlanResponse, StravaStatus } from "./types";

function stravaNoticeFromUrl(): string | null {
  const params = new URLSearchParams(window.location.search);
  const error = params.get("strava_error");
  const connected = params.get("strava");
  if (error) return `Strava connection failed (${error}).`;
  if (connected === "connected") return "Strava connected.";
  return null;
}

function App() {
  const [plan, setPlan] = useState<PlanResponse | null>(null);
  const [selectedWeek, setSelectedWeek] = useState(1);
  const [stravaStatus, setStravaStatus] = useState<StravaStatus>({ connected: false, athlete: null });
  const [notice, setNotice] = useState<string | null>(null);
  const [loadError, setLoadError] = useState<string | null>(null);

  useEffect(() => {
    setNotice(stravaNoticeFromUrl());
    if (window.location.search) {
      window.history.replaceState({}, "", window.location.pathname);
    }

    fetchPlan()
      .then(setPlan)
      .catch(() => setLoadError("Couldn't reach the plan API. Is the backend running?"));

    fetchStravaStatus()
      .then(setStravaStatus)
      .catch(() => {
        /* backend may not be configured for Strava yet; leave disconnected */
      });
  }, []);

  if (loadError) {
    return <div className="app-shell error-shell">{loadError}</div>;
  }

  if (!plan) {
    return <div className="app-shell">Loading plan…</div>;
  }

  const week = plan.weeks.find((w) => w.number === selectedWeek) ?? plan.weeks[0];

  return (
    <div className="app-shell">
      <Header />
      {notice && <div className="notice">{notice}</div>}

      <WeekSelector weeks={plan.weeks} selected={week.number} onSelect={setSelectedWeek} />
      <WeekSummary week={week} />

      {week.days.map((day) => (
        <DayCard key={day.day} day={day} typeConfig={plan.type_config} />
      ))}

      <StravaPanel status={stravaStatus} onStatusChange={setStravaStatus} />

      <RaceRules rules={plan.race_day_rules} />
      <Legend typeConfig={plan.type_config} />
    </div>
  );
}

export default App;
