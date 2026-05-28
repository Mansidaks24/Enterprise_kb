import os
import pandas as pd

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# =====================================================
# DATABASE DIRECTORY
# =====================================================

DATABASE_DIR = "/tmp/database_storage"

os.makedirs(
    DATABASE_DIR,
    exist_ok=True
)

# =====================================================
# DATABASE FILE
# =====================================================

DATABASE_PATH = os.path.join(
    DATABASE_DIR,
    "enterprise.db"
)

DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

# =====================================================
# SQLALCHEMY ENGINE
# =====================================================

engine = create_engine(
    DATABASE_URL,
    connect_args={
        "check_same_thread": False
    }
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# =====================================================
# LOAD CSV TO DATABASE
# =====================================================

def load_csv_to_db(
    csv_path: str,
    table_name: str
):

    df = pd.read_csv(csv_path)

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    return (
        f"Loaded {csv_path} "
        f"into table {table_name}"
    )