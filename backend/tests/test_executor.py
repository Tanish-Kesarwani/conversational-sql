from services.query_executor import QueryExecutor


sql = """
SELECT ProductID,
Name,
ListPrice
FROM Product
ORDER BY ListPrice DESC
LIMIT 5
"""


result = QueryExecutor.execute(
    sql
)


print()

print(result)