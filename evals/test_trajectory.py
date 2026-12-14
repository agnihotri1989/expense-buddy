import json
import time
from pathlib import Path

import pytest
from langchain_core.messages import AIMessage, HumanMessage

from src.agent import build_agent
from src.tools import EXPENSES

DATASET_PATH = Path(__file__).parent / "golden_dataset.json"
GOLDEN_CASES = json.loads(DATASET_PATH.read_text(encoding="utf-8"))

# is tests ka puspose check karna ki AI Agent ne sahi tools, sahi arguments, aur kitna time / tokens liye hain

# is function ka purpose har test chalne se pehle EXPENSES dictionary ko empty karna
@pytest.fixture(autouse=True)
def clear_expenses():
    """Reset in-memory expenses before each eval case."""
    EXPENSES.clear()


@pytest.mark.parametrize("case", GOLDEN_CASES, ids=lambda c: c["id"])
def test_agent_trajectory(case: dict):
    agent = build_agent()

    start = time.perf_counter()
    result = agent.invoke({"messages": [HumanMessage(content=case["input"])]})
    latency_s = time.perf_counter() - start
        
    tool_calls = []
    total_tokens = 0
    for msg in result["messages"]:
        if isinstance(msg, AIMessage):
            tool_calls.extend(msg.tool_calls)
            if msg.usage_metadata:
                total_tokens += msg.usage_metadata.get("total_tokens", 0)

    # 1. Trajectory sequence check
    actual_tools = [tc["name"] for tc in tool_calls]
    assert actual_tools == case["expected_tools"], (
        f"Expected {case['expected_tools']}, got {actual_tools}"
    )

    # 2. Tool arguments check
    for tc, expected in zip(tool_calls, case["expected_args"]):
        for key, val in expected.items():
            assert tc["args"].get(key) == val, (
                f"Tool {tc['name']} arg '{key}': expected {val}, got {tc['args'].get(key)}"
            )

    # 3. Latency & Token regression check
    assert latency_s <= case["max_latency_s"], (
        f"Latency {latency_s:.2f}s exceeded {case['max_latency_s']}s"
    )
    assert total_tokens <= case["max_tokens"], (
        f"Tokens {total_tokens} exceeded {case['max_tokens']}"
    )