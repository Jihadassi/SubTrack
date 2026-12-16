from datetime import date

import streamlit as st

from frontend.api_client import api_request
from frontend.components import CATEGORIES, INTERVALS


def subscription_form(key: str, subscription: dict | None = None):
    sub = subscription or {}

    with st.form(key, clear_on_submit=False):
        name = st.text_input(
            "Abonnementets navn",
            value=sub.get("name", ""),
        )

        col1, col2 = st.columns(2)

        with col1:
            category = st.selectbox(
                "Kategori",
                CATEGORIES,
                index=CATEGORIES.index(sub.get("category", "Andet")),
            )

            price = st.number_input(
                "Pris i kroner",
                min_value=0.01,
                max_value=1000000.0,
                value=sub.get("price", 9900) / 100,
                step=1.0,
                format="%.2f",
            )

        with col2:
            interval = st.selectbox(
                "Betalingsinterval",
                list(INTERVALS),
                index=list(INTERVALS).index(sub.get("interval", "monthly")),
                format_func=lambda value: INTERVALS[value],
            )

            payment = st.date_input(
                "Betalingsdato",
                value=date.fromisoformat(sub.get("next_payment", date.today().isoformat())),
                format="DD/MM/YYYY",
            )

        submitted = st.form_submit_button(
            "Gem ændringer" if subscription else "Tilføj abonnement",
            type="primary",
        )

    if submitted:
        if name is None or not name.strip():
            st.error("Indtast et navn.")
            return

        if price is None:
            st.error("Indtast en gyldig pris.")
            return

        data = {
            "name": name,
            "category": category,
            "price": round(price * 100),
            "interval": interval,
            "next_payment": payment.isoformat(),
        }

        if subscription:
            result = api_request(
                "PUT",
                f"/subscriptions/{sub['id']}",
                data,
            )
            message = "Abonnementet er opdateret."

        else:
            result = api_request("POST", "/subscriptions", data)
            message = "Abonnementet er tilføjet."

        if result is not None:
            st.session_state["message"] = message

            if not subscription:
                st.session_state["form_version"] = st.session_state.get("form_version", 0) + 1

            st.rerun()


def add_subscription_form() -> None:
    st.subheader("Tilføj et abonnement")

    version = st.session_state.get("form_version", 0)
    subscription_form(f"add_subscription_{version}")


def manage_subscriptions(subscriptions: list[dict]) -> None:
    st.subheader("Administrer dine abonnementer")

    if not subscriptions:
        st.info("Du har ingen abonnementer at administrere.")
        return

    selected = st.selectbox(
        "Vælg abonnement",
        subscriptions,
        format_func=lambda sub: sub["name"],
    )

    subscription_form(f"edit_{selected['id']}", selected)

    st.divider()

    confirmed = st.checkbox(
        f"Jeg ønsker at slette {selected['name']}",
        key=f"confirm_{selected['id']}",
    )

    if st.button("Slet abonnement", disabled=not confirmed):
        result = api_request(
            "DELETE",
            f"/subscriptions/{selected['id']}",
        )

        if result is not None:
            st.session_state["message"] = "Abonnementet er slettet."
            st.rerun()
