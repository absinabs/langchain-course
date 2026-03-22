from dotenv import load_dotenv
load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI 
#from tavily import TavilyClient
from langchain_tavily import TavilySearch

#tavily = TavilyClient()
#@tool
#def search(query: str) -> str:
#    """
#        tool that search over the internet
#        Args:
#            query: The search query to be executed.
#        Returns:   
#                the search results
#           
#    """
#    print(f"Searching for {query}")
#    return tavily.search(query=query)
#    return "Delhi weather is sunny"


llm = ChatOpenAI(model="gpt-4.1-mini")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from agents!")
    result = agent.invoke({"messages":[HumanMessage(content="search for 3 job postings for an ai engineer using langchain in the delhi NCR area on linkedin and list their details?")]})
    print(result)


if __name__ == "__main__":
    main()
