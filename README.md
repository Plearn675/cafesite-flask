# CafeSite — Flask


## Setup
1. Create a virtualenv (recommended). e.g. `python -m venv venv` and activate it.
2. `pip install -r requirements.txt`
3. Ensure the existing DB file is available at `/mnt/data/cafes.db` or update `app.config['SQLALCHEMY_DATABASE_URI']` in `app.py` to point to your local copy.
4. Run: `python app.py` or configure PyCharm run configuration to run `app.py`.


Open http://127.0.0.1:5000/


API endpoints:
- GET /api/cafes — list
- POST /api/cafes — add (JSON)
- DELETE /api/cafes/<id> — delete