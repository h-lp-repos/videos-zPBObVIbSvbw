import os
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage
from hr_agent import handle_hr_query
from tech_agent import handle_tech_query

# Simple classification based on keywords
def classify_query(query: str) -> str:
    if any(keyword in query.lower() for keyword in ["salary", "benefits", "vacation"]):
        return "HR"
    return "TECH"

def main():
    print("=== Orchestrator Agent ===")
    while True:
        query = input("User query (or 'exit'): ")
        if query.lower() == "exit":
            break
        domain = classify_query(query)
        if domain == "HR":
            response = handle_hr_query(query)
        else:
            response = handle_tech_query(query)
        print(f"{domain} Agent response:\n{response}\n")

if __name__ == "__main__":
    main()
