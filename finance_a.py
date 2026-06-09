from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools

load_dotenv()

def build_agent():
    return Agent(
    model=Groq(id="qwen/qwen3-32b"),
    tools=[YFinanceTools(), DuckDuckGoTools()],
    markdown=True,
    add_datetime_to_context = True,
    description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
    instructions=["Format your response using markdown and use tables to display data where possible."],
    )

groq_agent = build_agent()
groq_agent.print_response("Share the MFST stock price in INR and analyst recommendations, Use given tools whenever necessary and also show the exchange rate current one you used to convert")