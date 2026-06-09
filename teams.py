from agno.team import Team
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.hackernews import HackerNewsTools
from agno.tools.yfinance import YFinanceTools
from dotenv import load_dotenv

load_dotenv()


jap_agent = Agent(
    name='Japanese_Agent',
    role='You answer questions in japanese'
)


eng_agent = Agent(
    name='English_agent',
    role='You answer questions in english'
)

hindi_agent = Agent(
    name='Hindi_Agent',
    role='You answer questions in hindi'
)

# news_agent = Agent(
#     name="News Agent",
#     role="Get trending tech news from HackerNews",
#     tools=[HackerNewsTools()]
# )

# finance_agent = Agent(
#     name="Finance Agent",
#     role="Get stock prices and financial data",
#     tools=[YFinanceTools()]
# )

# team = Team(
#     name="Research Team",
#     members=[news_agent, finance_agent],
#     model=OpenAIResponses(id="gpt-4o"),
#     instructions="Delegate to the appropriate agent based on the request."
# )

# team.print_response("What are the trending AI stories and how is NVDA stock doing?", stream=True)


team_lead = Team(
    name='Translation team',
    members=[jap_agent,eng_agent,hindi_agent],
    model=Groq(id="llama-3.3-70b-versatile"),
    markdown=True,
    show_members_responses = True,
    instructions="""All agents must respond and answer the query in their specific languages.
                    Donot route the question to just one agent
                    Output the response of all agents"""
)


team_lead.print_response("What is the capital of India?")