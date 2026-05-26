import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///enterprise.db")


def load_csv_to_db(csv_path, table_name):

    df = pd.read_csv(csv_path)

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"{table_name} loaded successfully.")