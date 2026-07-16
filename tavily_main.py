from dotenv import load_dotenv
load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The search query string      
    Returns:
        str: The search result string
    """
    print(f"Searching for : {query}")
    return "Tokeyo weather is sunny" 

llm = ChatOpenAI()
tools = [search]
agent = create_agent(model=llm,tools=tools)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages":HumanMessage(content="What is the weather in Tokyo?")})
    print(result)

if __name__ == "__main__":
    main()
