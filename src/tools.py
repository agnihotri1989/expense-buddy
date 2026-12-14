from typing import Literal

from langchain_core.tools import tool

Category = Literal["food", "travel", "utilities", "other"]

BUDGETS: dict[str, float] = {
    "food": 5000.0,
    "travel": 3000.0,
    "utilities": 2000.0,
    "other": 1000.0,
}

EXPENSES: list[dict] = []


@tool
def add_expense(amount: float, category: Category, note: str) -> str:
    """Record a new expense. Use this whenever the user mentions spending money.

    Args:
        amount: The amount spent in INR (must be positive).
        category: One of 'food', 'travel', 'utilities', or 'other'.
        note: Short description of the expense (e.g., 'coffee', 'uber').
    """
    if amount <= 0:
        return "Error: Amount must be greater than 0."

    EXPENSES.append({"amount": amount, "category": category, "note": note})
    return f"Recorded expense: {amount} INR in '{category}' ({note})."


@tool
def get_remaining_budget(category: Category) -> str:
    """Get the remaining monthly budget for a given category.

    Args:
        category: One of 'food', 'travel', 'utilities', or 'other'.
    """
    total_budget = BUDGETS.get(category, 0.0)
    spent = sum(e["amount"] for e in EXPENSES if e["category"] == category)
    remaining = total_budget - spent
    return (
        f"Category '{category}': Budget={total_budget}, "
        f"Spent={spent}, Remaining={remaining} INR."
    )