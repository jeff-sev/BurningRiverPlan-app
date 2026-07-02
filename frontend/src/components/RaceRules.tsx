import type { RaceDayRule } from "../types";

export function RaceRules({ rules }: { rules: RaceDayRule[] }) {
  return (
    <div className="rules-card">
      <div className="eyebrow" style={{ marginBottom: 10 }}>
        Race Day Rules
      </div>
      {rules.map(([title, text]) => (
        <p key={title}>
          <span className="rule-title">{title}: </span>
          <span className="rule-text">{text}</span>
        </p>
      ))}
    </div>
  );
}
