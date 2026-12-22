
import pytest
from Main import Expense, get_earnings


# 1. Test creating an expense
def test_expense_creation():
    expense = Expense("Food", 25, "2026-12-22")

    assert expense.category == "Food"
    assert expense.amount == 25
    assert expense.date == "2026-12-22"


# 2. Test updating an expense
def test_update_amount():
    expense = Expense("Food", 25, "2026-12-22")

    expense.update_amount(40)

    assert expense.amount == 40


# 3. Test getting monthly income
def test_get_earnings(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3000")

    result = get_earnings()

    assert result == 3000


# 4. Test rejecting negative income
def test_negative_earnings(monkeypatch):
    inputs = iter(["-100", "3000"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = get_earnings()

    assert result == 3000


# 5. Test adding an expense
def test_add_expense(monkeypatch):
    import Main

    inputs = iter(["Food", "25", "2026-12-22"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    Main.expenses = []
    Main.add_expense()

    assert len(Main.expenses) == 1
    assert Main.expenses[0].amount == 25


# 6. Test calculating remaining balance
def test_remaining_balance():
    earnings = 3000
    total_expenses = 500

    remaining_balance = earnings - total_expenses

    assert remaining_balance == 2500



