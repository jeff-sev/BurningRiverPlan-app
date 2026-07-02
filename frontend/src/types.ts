export interface Day {
  day: string;
  type: string;
  label: string;
  miles: string;
  detail: string;
}

export interface Week {
  number: number;
  dates: string;
  start_date: string;
  end_date: string;
  title: string;
  focus: string;
  total_miles: string;
  long_run: string;
  key_workout?: boolean;
  days: Day[];
}

export interface TypeConfigEntry {
  color: string;
  bg: string;
  label: string;
}

export type TypeConfig = Record<string, TypeConfigEntry>;

export type RaceDayRule = [title: string, text: string];

export interface PlanResponse {
  weeks: Week[];
  type_config: TypeConfig;
  race_day_rules: RaceDayRule[];
}

export interface StravaAthlete {
  id: number;
  firstname: string;
  lastname: string;
  profile: string;
}

export interface StravaStatus {
  connected: boolean;
  athlete: StravaAthlete | null;
}

export interface StravaActivitySummary {
  id: number;
  name: string;
  date: string;
  miles: number;
  moving_time_s: number;
  type: string;
}

export interface WeekComparison {
  number: number;
  title: string;
  start_date: string;
  end_date: string;
  planned_low_miles: number | null;
  planned_high_miles: number | null;
  actual_miles: number;
  activity_count: number;
  activities: StravaActivitySummary[];
}

export interface CompareResponse {
  weeks: WeekComparison[];
}
