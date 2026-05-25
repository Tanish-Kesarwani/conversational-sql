from services.sql_workflow import SQLWorkflow


workflow = SQLWorkflow()


result = workflow.process_query(
    "Show top 5 products by list price"
)


print()

print(result)