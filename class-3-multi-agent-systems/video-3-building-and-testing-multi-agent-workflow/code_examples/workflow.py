import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

# Define function endpoints for routing

def route_to_hr(query: str) -> str:
    # Simulate HR agent response
    return f"HR Agent response to '{query}'"


def route_to_tech(query: str) -> str:
    # Simulate Tech agent response
    return f"Tech Agent response to '{query}'"


def classify_and_route(query: str) -> str:
    functions = [
        {
            "name": "route_to_hr",
            "description": "Route query to HR agent",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"],
            },
        },
        {
            "name": "route_to_tech",
            "description": "Route query to Tech agent",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"],
            },
        },
    ]
    response = openai.ChatCompletion.create(
        model="gpt-4-0613",
        messages=[{"role": "user", "content": query}],
        functions=functions,
        function_call={"name": "auto"},
    )
    message = response["choices"][0]["message"]
    if message.get("function_call"):
        name = message["function_call"]["name"]
        args = message["function_call"]["arguments"]
        if name == "route_to_hr":
            return route_to_hr(args["query"])
        elif name == "route_to_tech":
            return route_to_tech(args["query"])
    return "Could not route the query."


def main():
    print("=== Multi-Agent Workflow with OpenAI Function Calling ===")
    while True:
        query = input("User query (or 'exit'): ")
        if query.lower() in ("exit", "quit"):
            break
        result = classify_and_route(query)
        print(f"Response:\n{result}\n")


if __name__ == "__main__":
    main()
