"""Build the denormalized analytics table with joins and derived features."""
from sqlalchemy import text
import pandas as pd
from .utils import get_engine

def build_analytics():
    engine = get_engine()
    with engine.begin() as conn:
        query = text("""
            SELECT d.district_id,
                   d.district_name,
                   d.state,
                   cr.year,
                   cr.civics_proficiency_rate,
                   cr.civics_participation_rate,
                   dm.pct_ell, dm.pct_frl, dm.pct_swd,
                   dm.pct_hispanic, dm.pct_black, dm.pct_white, dm.pct_asian,
                   dm.attendance_rate, dm.student_teacher_ratio, dm.expenditure_per_pupil,
                   CASE WHEN cr.civics_proficiency_rate >= 60 THEN 1 ELSE 0 END AS meets_target
            FROM civics_results cr
            JOIN districts d ON d.district_id = cr.district_id
            LEFT JOIN demographics dm ON dm.district_id = cr.district_id AND dm.year = cr.year
        """)
        df = pd.read_sql(query, conn)
        df.to_sql("analytics", conn, if_exists="replace", index=False)
    print("Analytics table built.")

if __name__ == "__main__":
    build_analytics()
