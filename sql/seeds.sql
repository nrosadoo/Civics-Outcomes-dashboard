INSERT OR IGNORE INTO districts (district_id, district_name, state) VALUES
('120001', 'Sample Unified', 'FL'),
('120002', 'River City Schools', 'FL');

INSERT OR REPLACE INTO civics_results (district_id, year, civics_proficiency_rate, civics_participation_rate, assessment_vendor) VALUES
('120001', 2022, 58.0, 95.0, 'StateAssessment'),
('120001', 2023, 62.5, 96.1, 'StateAssessment'),
('120002', 2022, 47.2, 93.5, 'StateAssessment'),
('120002', 2023, 51.9, 94.0, 'StateAssessment');

INSERT OR REPLACE INTO demographics (district_id, year, pct_ell, pct_frl, pct_swd, pct_hispanic, pct_black, pct_white, pct_asian, attendance_rate, student_teacher_ratio, expenditure_per_pupil) VALUES
('120001', 2022, 8.1, 52.3, 12.0, 34.2, 21.3, 39.0, 2.8, 94.5, 17.6, 10450),
('120001', 2023, 8.3, 51.7, 11.8, 34.9, 20.9, 38.6, 2.9, 94.8, 17.3, 10620),
('120002', 2022, 12.5, 68.0, 13.2, 41.0, 28.0, 27.5, 1.5, 93.9, 18.2, 9875),
('120002', 2023, 12.9, 66.4, 12.7, 41.6, 27.4, 27.9, 1.6, 94.1, 18.0, 10020);
