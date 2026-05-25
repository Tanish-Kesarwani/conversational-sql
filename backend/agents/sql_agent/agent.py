from services.llm_service import LLMService
from services.schema_service import SchemaService


class SQLAgent:

    def __init__(self):

        self.llm = LLMService.get_llm()
        self.schema_service = SchemaService()


    def _build_schema_context(self) -> str:

        schema = self.schema_service.get_schema()

        schema_text = ""

        for table, columns in schema.items():

            schema_text += (
                f"\nTable: {table}\n"
                f"Columns: {', '.join(columns)}\n"
            )

        return schema_text


    def _clean_sql_response(
        self,
        sql: str
    ) -> str:

        sql = sql.strip()

        sql = sql.replace(
            "```sql",
            ""
        )

        sql = sql.replace(
            "```",
            ""
        )

        return sql.strip()


    def generate_sql(
        self,
        user_query: str
    ) -> str:

        schema_context = self._build_schema_context()

        prompt = f"""
You are an expert SQL generator.

Database Schema:

{schema_context}

Rules:
1. Return ONLY SQL
2. Do not explain anything
3. Do not use markdown
4. Use SQLite syntax only
5. Use only provided tables and columns
6. Generate executable SQL

Question:
{user_query}

SQL:
"""

        try:

            response = self.llm.invoke(
                prompt
            )

            generated_sql = (
                self._clean_sql_response(
                    response.content
                )
            )

            return generated_sql

        except Exception as e:

            raise Exception(
                f"SQL generation failed: {str(e)}"
            )