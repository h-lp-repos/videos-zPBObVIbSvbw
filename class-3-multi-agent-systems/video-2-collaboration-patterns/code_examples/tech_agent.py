import os
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage

# Tech Agent: handles technical queries
def handle_tech_query(query: str) -> str:
    llm = ChatOpenAI(temperature=0, openai_api_key=os.getenv("OPENAI_API_KEY"))
    prompt = f"You are a technical support AI. Answer the following technical question: '{query}'"
    response = llm([HumanMessage(content=prompt)])
    return response.content
