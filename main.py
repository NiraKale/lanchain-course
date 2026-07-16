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

from langchain_tavily import TavilySearch




load_dotenv()
import os


def main():
    print("Hello from langchain-course!")
    llm = ChatOpenAI(temperature=0, model="gpt-5")
    tools = [TavilySearch()]
    agent = create_agent(model=llm, tools=tools)  
    response = agent.invoke({"messages": [HumanMessage(content="Search me job opportunities for AI engineer in Mumbai Area")]})
    print(response)


if __name__ == "__main__":
    main()
