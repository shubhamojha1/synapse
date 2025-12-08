import ollama
from synapse.memory.adapters import LocalMemoryAdapter

# router = 

# memory = ""
# user query
# step 1 -> retrieve memory relevant
# memory = []
# memory.append(["Q4 2024 revenue reached $2.5M, representing a 15% increase from Q3", 
#                {"type": "financial", 
#                 "quarter": "Q4"}])
# memory.append(["Customer satisfaction score improved to 4.8/5.0 in Q4", 
#                {"type": "metrics", 
#                 "quarter": "Q4"}])
# memory.append(["Launched three new product features in November 2024", 
#                {"type": "product", 
#                 "quarter": "Q4"}])
# memory.append(["Team expanded by 10 engineers in Q4", 
#                {"type": "hr", "quarter": "Q4"}])
# memory.append(["Q3 2024 revenue was $2.17M", 
#                {"type": "financial", "quarter": "Q3"}])

# print(memory)
# step 2 -> router
# Pipeline:
#     1. Allocate budget for agent
#     2. Search memory for relevant context
#     3. Score memories by importance
#     4. Select top memories within budget
#     5. Prune selected context if needed
#     6. Format for agent role

def main() -> None:
    memory = LocalMemoryAdapter()
    memory.add("Q4 2024 revenue reached $2.5M, representing a 15% increase from Q3", {"type": "financial", "quarter": "Q4"})
    memory.add("Customer satisfaction score improved to 4.8/5.0 in Q4", {"type": "metrics", "quarter": "Q4"})
    memory.add("Launched three new product features in November 2024", {"type": "product", "quarter": "Q4"})
    memory.add("Team expanded by 10 engineers in Q4", {"type": "hr", "quarter": "Q4"})
    memory.add("Q3 2024 revenue was $2.17M", {"type": "financial", "quarter": "Q3"})

    print(memory.get_all())

    # user_query = "Analyze our Q4 2024 business performance and provide key insights"
    # response = ollama.chat(
    #     model='mistral:7b',
    #     messages = [
    #     {
    #         'role': 'system',
    #         'content': 'You are a helpful assistant.',
    #     },
    #     {
    #         'role': 'user',
    #         'content': f'{memory}\n\n{user_query}',
    #     },
    # ],
    # )

    # print(response['message']['content'])


if __name__ == "__main__":
    main()