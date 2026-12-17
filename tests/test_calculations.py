from datetime import date
from unittest.mock import patch

from backend.calculations import (
    calculate_savings,
    monthly_cost,
    next_payment_date,
    total_monthly,
    total_yearly,
    yearly_cost,
)


def test_monthly_cost():
    assert monthly_cost(10000, "monthly") == 100
    assert monthly_cost(120000, "yearly") == 100


def test_yearly_cost():
    assert yearly_cost(10000, "monthly") == 1200
    assert yearly_cost(120000, "yearly") == 1200


def test_empty_subscriptions():
    assert total_monthly([]) == 0
    assert total_yearly([]) == 0


def test_total_costs():
    subscriptions = [
        {"price": 10000, "interval": "monthly"},
        {"price": 60000, "interval": "yearly"},
    ]

    assert total_monthly(subscriptions) == 150
    assert total_yearly(subscriptions) == 1800


def test_next_monthly_payment():
    with patch("backend.calculations.date") as mock_date:
        mock_date.today.return_value = date(2027, 2, 1)
        mock_date.fromisoformat = date.fromisoformat
        mock_date.side_effect = date

        assert next_payment_date("2027-01-31", "monthly") == date(2027, 2, 28)


def test_next_yearly_payment():
    with patch("backend.calculations.date") as mock_date:
        mock_date.today.return_value = date(2027, 1, 1)
        mock_date.fromisoformat = date.fromisoformat
        mock_date.side_effect = date

        assert next_payment_date("2026-06-15", "yearly") == date(2027, 6, 15)


def test_calculate_savings():
    subscriptions = [
        {"price": 10000, "interval": "monthly"},
        {"price": 10000, "interval": "monthly"},
    ]

    result = calculate_savings(subscriptions, [subscriptions[0]])

    assert result["monthly"] == 100
    assert result["yearly"] == 1200
    assert result["three_years"] == 3600
    assert result["five_years"] == 6000
    assert result["before"] == 200
    assert result["after"] == 100
    assert result["percentage"] == 50
    assert result["remaining"] == 50


def test_no_selected_subscriptions():
    subscriptions = [
        {"price": 10000, "interval": "monthly"},
    ]

    result = calculate_savings(subscriptions, [])

    assert result["monthly"] == 0
    assert result["yearly"] == 0
    assert result["before"] == result["after"]
    assert result["percentage"] == 0
    assert result["remaining"] == 100


def test_empty_savings():
    result = calculate_savings([], [])

    assert result["monthly"] == 0
    assert result["yearly"] == 0
    assert result["before"] == 0
    assert result["after"] == 0
    assert result["percentage"] == 0
