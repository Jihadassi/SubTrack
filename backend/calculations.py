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
