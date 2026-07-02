import type { TypeConfig } from "../types";

export function Legend({ typeConfig }: { typeConfig: TypeConfig }) {
  return (
    <div className="legend">
      {Object.entries(typeConfig)
        .filter(([key]) => key !== "race")
        .map(([key, cfg]) => (
          <span className="legend-item" key={key}>
            <span className="legend-swatch" style={{ background: cfg.color }} />
            {cfg.label}
          </span>
        ))}
    </div>
  );
}
