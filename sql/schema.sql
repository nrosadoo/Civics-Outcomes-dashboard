CREATE TABLE IF NOT EXISTS districts (
  district_id TEXT PRIMARY KEY,
  district_name TEXT NOT NULL,
  state TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS civics_results (
  district_id TEXT NOT NULL,
  year INTEGER NOT NULL,
  civics_proficiency_rate REAL,
  civics_participation_rate REAL,
  assessment_vendor TEXT,
  PRIMARY KEY (district_id, year),
  FOREIGN KEY(district_id) REFERENCES districts(district_id)
);
CREATE TABLE IF NOT EXISTS demographics (
  district_id TEXT NOT NULL,
  year INTEGER NOT NULL,
  pct_ell REAL,
  pct_frl REAL,
  pct_swd REAL,
  pct_hispanic REAL,
  pct_black REAL,
  pct_white REAL,
  pct_asian REAL,
  attendance_rate REAL,
  student_teacher_ratio REAL,
  expenditure_per_pupil REAL,
  PRIMARY KEY (district_id, year),
  FOREIGN KEY(district_id) REFERENCES districts(district_id)
);
CREATE TABLE IF NOT EXISTS analytics AS SELECT 0 AS stub;
