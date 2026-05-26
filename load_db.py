from app.database.db import load_csv_to_db

load_csv_to_db(
    "data/structured/employees.csv",
    "employees"
)