from html import escape

import streamlit as st

from backend.calculations import calculate_savings, monthly_cost
from frontend.components import format_price, stat_card


def savings_calculator(subscriptions: list[dict]) -> None:
    st.subheader("Hvad kan du spare?")

    if not subscriptions:
        st.info("Tilføj et abonnement for at beregne dine besparelser.")
        return

    st.caption("Vælg de abonnementer, du overvejer at undvære.")

    selected = []

    for sub in subscriptions:
        monthly = monthly_cost(sub["price"], sub["interval"])

        with st.container(border=True):
            left, right = st.columns([3, 1])

            with left:
                checked = st.checkbox(
                    sub["name"],
                    key=f"saving_{sub['id']}",
                )

            with right:
                st.write(f"{format_price(monthly)}/md.")

            if checked:
                selected.append(sub)

    savings = calculate_savings(subscriptions, selected)

    st.divider()

    stat_card(
        "Din potentielle månedlige besparelse",
        format_price(savings["monthly"]),
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        stat_card("Efter 1 år", format_price(savings["yearly"]))

    with col2:
        stat_card("Efter 3 år", format_price(savings["three_years"]))

    with col3:
        stat_card("Efter 5 år", format_price(savings["five_years"]))

    st.html(f"""
        <div class="panel">
            <div class="panel-title">Dine månedlige udgifter</div>

            <div class="category-row">
                <span>Før</span>
                <span>{escape(format_price(savings["before"]))}</span>
            </div>

            <div class="progress-track">
                <div class="progress-fill"
                     style="width:100%; background:#A7F3D0">
                </div>
            </div>

            <div class="category-row">
                <span>Efter</span>
                <span>{escape(format_price(savings["after"]))}</span>
            </div>

            <div class="progress-track">
                <div class="progress-fill"
                     style="width:{savings["remaining"]:.2f}%">
                </div>
            </div>

            <div class="subscription-detail">
                Du reducerer dine udgifter med {savings["percentage"]:.1f}%.
            </div>
        </div>
    """)

    st.caption(
        "Dette er en simulation med uændrede priser. "
        "Ingen abonnementer bliver slettet eller opsagt."
    )
