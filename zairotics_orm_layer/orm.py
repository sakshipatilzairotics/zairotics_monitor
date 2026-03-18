import sqlite3


class BaseModel:

    db_name = "zairotics_orm.db"
    table_name = ""

    @classmethod
    def get_connection(cls):
        return sqlite3.connect(cls.db_name)

    @classmethod
    def create_table(cls, fields: str):
        conn = cls.get_connection()
        cursor = conn.cursor()

        query = f"CREATE TABLE IF NOT EXISTS {cls.table_name} ({fields})"
        cursor.execute(query)

        conn.commit()
        conn.close()

    @classmethod
    def insert(cls, columns: str, values: tuple):
        conn = cls.get_connection()
        cursor = conn.cursor()

        placeholders = ",".join(["?"] * len(values))
        query = f"INSERT INTO {cls.table_name} ({columns}) VALUES ({placeholders})"

        cursor.execute(query, values)
        conn.commit()
        conn.close()

    @classmethod
    def fetch_all(cls):
        conn = cls.get_connection()
        cursor = conn.cursor()

        cursor.execute(f"SELECT * FROM {cls.table_name}")
        data = cursor.fetchall()

        conn.close()
        return data