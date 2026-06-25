from dotenv import load_dotenv
load_dotenv()

from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent as create_agent
from tavily import TavilyClient


tavily = TavilyClient()



@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result    
    """
    print(f"Searching for {query}")
    return tavily.search(query=query)


llm = ChatOllama(temperature=0, model="qwen2.5:3b")
tools = [search]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from react-agent!")
    result = agent.invoke({"messages": [HumanMessage(content="search for 3 job postings for an ai engineer using langchain?")]})
    final_response = result["messages"][-1].content
    print(final_response)
   # print(result)


if __name__ == "__main__":
    main()