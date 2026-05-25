from agents.sql_agent.agent import SQLAgent


agent=SQLAgent()


sql=agent.generate_sql(
    "Show top 5 products by list price"
)

print()

print(sql)