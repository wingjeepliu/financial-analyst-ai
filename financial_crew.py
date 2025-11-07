import os
from dotenv import load_dotenv
from crewai import Agent
from crewai_tools import SerperDevTool

from financial_tools import get_financial_data
load_dotenv()

# --1 create the Tools
serper_api_key = os.getenv("SERPER_API_KEY")
serper_tool = SerperDevTool(api_key=serper_api_key)
financial_tool = get_financial_data

# --2 create the Agent
tools = [serper_tool, financial_tool]
researcher = Agent(
    role="Senior Stock Researcher",
    goals='Gather all critical news, sentiment, and financial data for a given stock to inform an investment decision.',
    backstory="""You are a seasoned stock researcher with 20 years
    of experience. You are a master at sifting through news
    and financial reports to find the most relevant information.
    You are objective, data-driven, and leave no stone unturned.""",
    tools=tools,
    allow_delegation=False,
    verbose=True
)