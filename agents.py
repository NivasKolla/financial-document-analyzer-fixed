
from crewai.agents import Agent
from langchain_openai import ChatOpenAI
from tools import FinancialDocumentTool
llm=ChatOpenAI(model="gpt-4o-mini")
financial_analyst=Agent(role="Analyst",goal="Analyze docs",backstory="Expert",tools=[FinancialDocumentTool.read_data_tool],llm=llm)
