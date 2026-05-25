from agents.retry_agent.agent import RetryAgent


agent = RetryAgent()


result = agent.retry(

    user_query="Show top products",

    previous_sql="""
    SELECT *
    FROM Product;
    """,

    error_message="syntax error"
)


print()

print(result)