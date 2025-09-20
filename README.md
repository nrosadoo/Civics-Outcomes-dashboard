# Civics Education Outcomes Dashboard

End-to-end project: ingest civics outcomes and demographics, explore equity gaps, run a simple model, and serve a Streamlit dashboard.

## Quickstart
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export DATABASE_URL="sqlite:///./civics.sqlite"
python -m src.data_ingest
python -m src.features
python -m src.modeling
streamlit run app/streamlit_app.py
