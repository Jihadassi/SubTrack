from html import escape

import streamlit as st

from backend.calculations import monthly_cost, total_yearly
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

    annual_saving = total_yearly(selected)
    monthly_saving = annual_saving / 12

    before = total_yearly(subscriptions) / 12
    after = before - monthly_saving

    percentage = monthly_saving / before * 100 if before else 0
    remaining = 100 - percentage

    st.divider()

    stat_card(
        "Din potentielle månedlige besparelse",
        format_price(monthly_saving),
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        stat_card("Efter 1 år", format_price(annual_saving))

    with col2:
        stat_card("Efter 3 år", format_price(annual_saving * 3))

    with col3:
        stat_card("Efter 5 år", format_price(annual_saving * 5))

    st.html(f"""
        <div class="panel">
            <div class="panel-title">Dine månedlige udgifter</div>

            <div class="category-row">
                <span>Før</span>
                <span>{escape(format_price(before))}</span>
            </div>

            <div class="progress-track">
                <div class="progress-fill"
                     style="width:100%; background:#A7F3D0">
                </div>
            </div>

            <div class="category-row">
                <span>Efter</span>
                <span>{escape(format_price(after))}</span>
            </div>

            <div class="progress-track">
                <div class="progress-fill"
                     style="width:{remaining:.2f}%">
                </div>
            </div>

            <div class="subscription-detail">
                Du reducerer dine udgifter med {percentage:.1f}%.
            </div>
        </div>
    """)

    st.caption(
        "Dette er en simulation med uændrede priser. "
        "Ingen abonnementer bliver slettet eller opsagt."
    )
