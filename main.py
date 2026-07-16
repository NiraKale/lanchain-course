from pathlib import Path

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage 
from langchain_openai import ChatOpenAI
from tavily import TavilyClient 

tavily = TavilyClient()

@tool 
def search(query: str) -> str:
    """Searches the web for the given query and returns a summary of the results.
        Args: 
            query: The query to search for
        Returns:
            The search result
    """
    print(f"Searching for {query}")
    search_results = tavily.search(query)
    return search_results

load_dotenv()
import os


def main():
    print("Hello from langchain-course!")
    llm = ChatOpenAI(temperature=0, model="gpt-5")
    tools = [search]
    agent = create_agent(model=llm, tools=tools)  
    response = agent.invoke({"messages": [HumanMessage(content="What is weather in Tokyo?")]})
    print(response)


if __name__ == "__main__":
    main()
