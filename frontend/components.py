from html import escape

import streamlit as st

from backend.calculations import monthly_cost, next_payment_date

CATEGORY_COLORS = {
    "Streaming": "#B91C1C",
    "Musik": "#15803D",
    "Gaming": "#2563EB",
    "Fitness": "#C2410C",
    "Mobil og internet": "#0369A1",
    "Software": "#7C3AED",
    "Forsikring": "#475569",
    "Andet": "#64748B",
}

CATEGORIES = list(CATEGORY_COLORS)

INTERVALS = {
    "monthly": "Månedligt",
    "yearly": "Årligt",
}


def format_price(amount: float) -> str:
    return f"{amount:,.2f}".replace(",", " ").replace(".", ",") + " kr."


def brand() -> None:
    st.html("""
        <div class="brand">
            <div class="brand-icon">💳</div>
            <div>
                <div class="brand-title">SubTrack</div>
                <div class="brand-subtitle">
                    Dine abonnementer. Dit overblik.
                </div>
            </div>
        </div>
    """)


def stat_card(label: str, value: str) -> None:
    st.html(f"""
        <div class="stat-card">
            <div class="stat-label">{escape(label)}</div>
            <div class="stat-value">{escape(value)}</div>
        </div>
    """)


def subscription_card(sub: dict) -> None:
    name = escape(sub["name"])
    category = escape(sub["category"])
    interval = INTERVALS[sub["interval"]]
    color = CATEGORY_COLORS[sub["category"]]
    initial = escape(sub["name"][0].upper())

    monthly = format_price(monthly_cost(sub["price"], sub["interval"]))
    actual_price = format_price(sub["price"] / 100)

    payment = next_payment_date(
        sub["next_payment"],
        sub["interval"],
    ).strftime("%d-%m-%Y")

    st.html(f"""
        <div class="subscription-card">
            <div class="subscription-icon" style="background:{color}">
                {initial}
            </div>
            <div class="subscription-info">
                <div class="subscription-name">{name}</div>
                <div class="subscription-detail">
                    {category} · {interval} · {actual_price}
                </div>
                <div class="subscription-detail">
                    Næste betaling: {payment}
                </div>
            </div>
            <div class="subscription-price">
                {monthly}
                <div class="subscription-detail">pr. måned</div>
            </div>
        </div>
    """)


def category_overview(subscriptions: list[dict]) -> None:
    expenses = {}

    for sub in subscriptions:
        category = sub["category"]
        expenses[category] = expenses.get(category, 0) + monthly_cost(
            sub["price"],
            sub["interval"],
        )

    total = sum(expenses.values())

    content = '<div class="panel">'
    content += '<div class="panel-title">Fordeling af udgifter</div>'

    for category, amount in sorted(
        expenses.items(),
        key=lambda item: item[1],
        reverse=True,
    ):
        percentage = amount / total * 100 if total else 0

        content += f"""
        <div class="category-row">
            <span>{escape(category)}</span>
            <span>{format_price(amount)} · {percentage:.0f}%</span>
        </div>
        <div class="progress-track">
            <div class="progress-fill"
                 style="width:{percentage:.2f}%"></div>
        </div>
        """

    content += "</div>"

    st.html(content)


def upcoming_payments(subscriptions: list[dict]) -> None:
    upcoming = sorted(
        subscriptions,
        key=lambda sub: next_payment_date(
            sub["next_payment"],
            sub["interval"],
        ),
    )

    content = '<div class="panel">'
    content += '<div class="panel-title">Kommende betalinger</div>'

    for sub in upcoming:
        payment = next_payment_date(
            sub["next_payment"],
            sub["interval"],
        ).strftime("%d-%m-%Y")

        content += f"""
        <div class="payment-row">
            <div>
                <div class="subscription-name">
                    {escape(sub["name"])}
                </div>
                <div class="subscription-detail">{payment}</div>
            </div>
            <strong>{format_price(sub["price"] / 100)}</strong>
        </div>
        """

    content += "</div>"

    st.html(content)
