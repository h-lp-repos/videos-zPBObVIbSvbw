import os
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage

# HR Agent: handles HR-related queries
def handle_hr_query(query: str) -> str:
    llm = ChatOpenAI(temperature=0, openai_api_key=os.getenv("OPENAI_API_KEY"))
    prompt = f"You are an HR specialist AI. Answer the following HR-related question: '{query}'"
    response = llm([HumanMessage(content=prompt)])
    return response.content
