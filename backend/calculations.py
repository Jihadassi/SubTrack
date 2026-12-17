from calendar import monthrange
from datetime import date


def monthly_cost(price: int, interval: str) -> float:
    if interval == "yearly":
        return price / 1200

    return price / 100


def yearly_cost(price: int, interval: str) -> float:
    if interval == "monthly":
        return price * 12 / 100

    return price / 100


def total_monthly(subscriptions: list[dict]) -> float:
    return round(
        sum(monthly_cost(sub["price"], sub["interval"]) for sub in subscriptions),
        2,
    )


def total_yearly(subscriptions: list[dict]) -> float:
    return round(
        sum(yearly_cost(sub["price"], sub["interval"]) for sub in subscriptions),
        2,
    )


def next_payment_date(
    payment_date: str,
    interval: str,
) -> date:
    original = date.fromisoformat(payment_date)
    today = date.today()
    payment = original
    months = 0

    while payment < today:
        months += 12 if interval == "yearly" else 1

        year = original.year + (original.month - 1 + months) // 12
        month = (original.month - 1 + months) % 12 + 1
        day = min(original.day, monthrange(year, month)[1])

        payment = date(year, month, day)

    return payment


def calculate_savings(
    subscriptions: list[dict],
    selected: list[dict],
) -> dict[str, float]:
    annual_saving = total_yearly(selected)
    monthly_saving = annual_saving / 12

    before = total_yearly(subscriptions) / 12
    after = before - monthly_saving

    percentage = monthly_saving / before * 100 if before else 0
    remaining = 100 - percentage

    return {
        "monthly": monthly_saving,
        "yearly": annual_saving,
        "three_years": annual_saving * 3,
        "five_years": annual_saving * 5,
        "before": before,
        "after": after,
        "percentage": percentage,
        "remaining": remaining,
    }
