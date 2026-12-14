import pytest

from src.tools import EXPENSES, add_expense, get_remaining_budget


@pytest.fixture(autouse=True)
def clear_expenses():
    """Reset in-memory expenses before each test."""
    EXPENSES.clear()


def test_add_expense_records_item():
    result = add_expense.invoke(
        {"amount": 450.0, "category": "food", "note": "coffee"}
    )
    assert "Recorded expense: 450.0 INR in 'food' (coffee)." == result
    assert len(EXPENSES) == 1


def test_get_remaining_budget_after_expense():
    add_expense.invoke({"amount": 1200.0, "category": "food", "note": "lunch"})
    result = get_remaining_budget.invoke({"category": "food"})
    assert "Remaining=3800.0 INR" in result