import type { Week } from "../types";

export function WeekSummary({ week }: { week: Week }) {
  return (
    <div className="week-card">
      <div className="week-card-row">
        <div>
          <div className="week-card-title">
            Week {week.number}: {week.title}
          </div>
          <div className="week-card-dates">{week.dates}</div>
        </div>
        <div className="week-card-miles">
          <div className="week-card-miles-label">Weekly</div>
          <div className="week-card-miles-value">{week.total_miles}</div>
        </div>
      </div>
      <div className="focus-box">{week.focus}</div>
    </div>
  );
}
