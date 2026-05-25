from services.schema_service import SchemaService


service = SchemaService()


schema = service.get_schema()


for table, columns in list(schema.items())[:5]:

    print()

    print(f"Table: {table}")

    print(
        f"Columns: {columns}"
    )