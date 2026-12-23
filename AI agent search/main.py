from dotenv import load_dotenv
from typing import List
from pydantic import BaseModel,Field
load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool 
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
class Source(BaseModel):
    """"Schema for a source used by the agent"""
    url:str = Field(description="The URL of the source")#description → indique au LLM que ce champ doit contenir la réponse à la question.
class AgentResponse(BaseModel):
    """Schema for agnet response with answer and sources"""
    answer:str = Field(description="The agent's answer to the query")
    sources:List[Source] = Field(default_factory=list,description="List of sources used to genrate the answer ")
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
tools=[TavilySearch()]
agent = create_agent(model=llm,tools=tools,response_format=AgentResponse)

def main():

    print("Hello from ai-agent-search!")
    result = agent.invoke({"messages": [HumanMessage(content="What is the weather in Tokyo")]})
    print(result["messages"][-1].text)

if __name__ == "__main__":
    main()
