from langchain_core.messages import HumanMessage

from src.agent import build_agent
from src.tracing import get_callbacks


def main():
    agent = build_agent()
    callbacks = get_callbacks()
    print("Expense Buddy ready! Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            break
        if not user_input:
            continue

        result = agent.invoke({"messages": [HumanMessage(content=user_input)]},
                              config={"callbacks": callbacks},)
        print(f"Buddy: {result['messages'][-1].content}\n")


if __name__ == "__main__":
    main()