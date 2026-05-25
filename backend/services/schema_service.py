from sqlalchemy import inspect

from db.connection import engine


class SchemaService:

    def __init__(self):

        self.inspector = inspect(engine)


    def get_tables(self):

        return self.inspector.get_table_names()


    def get_schema(self):

        schema = {}

        tables = self.get_tables()

        for table in tables:

            columns = self.inspector.get_columns(
                table
            )

            schema[table] = [

                column["name"]

                for column in columns
            ]

        return schema