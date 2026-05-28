from sqlalchemy import inspect

from app.database.db import engine

# =====================================================
# GET DATABASE SCHEMA
# =====================================================

def get_database_schema():

    inspector = inspect(engine)

    schema = ""

    tables = inspector.get_table_names()

    # =================================================
    # LOOP TABLES
    # =================================================

    for table in tables:

        schema += (
            f"\nTABLE: {table}\n"
        )

        columns = inspector.get_columns(
            table
        )

        # =============================================
        # LOOP COLUMNS
        # =============================================

        for column in columns:

            column_name = (
                column["name"]
            )

            column_type = (
                str(column["type"])
            )

            schema += (
                f"- {column_name} "
                f"({column_type})\n"
            )

    return schema