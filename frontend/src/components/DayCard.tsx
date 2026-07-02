import type { Day, TypeConfig } from "../types";

export function DayCard({ day, typeConfig }: { day: Day; typeConfig: TypeConfig }) {
  const config = typeConfig[day.type];
  const miles = day.miles || "—";
  const milesColor = day.miles ? config.color : "#374151";
  const labelColor = day.type === "race" ? "#FBBF24" : "#F9FAFB";

  return (
    <div className="day-card" style={{ borderColor: `${config.color}55` }}>
      <div className="day-row">
        <div className="day-date">{day.day}</div>
        <div className="badge" style={{ color: config.color, background: config.bg }}>
          {config.label}
        </div>
        <div className="day-label" style={{ color: labelColor }}>
          {day.label}
        </div>
        <div className="day-miles" style={{ color: milesColor }}>
          {miles}
        </div>
      </div>
      <div className="detail">{day.detail}</div>
    </div>
  );
}
