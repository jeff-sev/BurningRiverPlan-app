import type { Week } from "../types";

interface Props {
  weeks: Week[];
  selected: number;
  onSelect: (weekNumber: number) => void;
}

export function WeekSelector({ weeks, selected, onSelect }: Props) {
  return (
    <div className="week-selector" role="tablist" aria-label="Select week">
      {weeks.map((week) => (
        <button
          key={week.number}
          type="button"
          role="tab"
          aria-selected={week.number === selected}
          className={`week-pill ${week.number === selected ? "week-pill--active" : ""}`}
          onClick={() => onSelect(week.number)}
        >
          WK {week.number}
        </button>
      ))}
    </div>
  );
}
