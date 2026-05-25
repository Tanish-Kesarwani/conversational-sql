from agents.validation_agent.agent import ValidationAgent


good_sql = """
SELECT *
FROM Product
LIMIT 5
"""

bad_sql = """
SELEC Product
"""

insert_sql = """
INSERT INTO Product VALUES(1)
"""


print()

print(
    ValidationAgent.validate(
        good_sql
    )
)

print()

print(
    ValidationAgent.validate(
        bad_sql
    )
)

print()

print(
    ValidationAgent.validate(
        insert_sql
    )
)