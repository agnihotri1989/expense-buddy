from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent

from src.tools import add_expense, get_remaining_budget

load_dotenv()

SYSTEM_PROMPT = (
    "You are Smart Expense & Budget Buddy. "
    "Always use tools to record expenses and check remaining budgets. "
    "Be concise and helpful."
)


def build_agent():
    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0)
    tools = [add_expense, get_remaining_budget]
    return create_react_agent(llm, tools=tools, prompt=SYSTEM_PROMPT)