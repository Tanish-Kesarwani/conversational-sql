from sqlalchemy import text

from db.connection import engine


try:

    with engine.connect() as connection:

        result = connection.execute(
            text(
                """
                SELECT COUNT(*)
                FROM Customer
                """
            )
        )

        count=result.scalar()

        print(
            f"Database connected successfully"
        )

        print(
            f"Customer count: {count}"
        )


except Exception as e:

    print(
        f"Error: {e}"
    )