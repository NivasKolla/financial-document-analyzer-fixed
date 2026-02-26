
from crewai import Task
from agents import financial_analyst
from tools import FinancialDocumentTool
analyze_financial_document=Task(description="Analyze {file_path} for {query}",expected_output="Insights",agent=financial_analyst,tools=[FinancialDocumentTool.read_data_tool])
