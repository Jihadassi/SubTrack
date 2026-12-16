from pathlib import Path

import streamlit as st

from backend.calculations import total_monthly, total_yearly
from frontend.api_client import api_request
from frontend.components import (
    brand,
    category_overview,
    format_price,
    stat_card,
    subscription_card,
    upcoming_payments,
)
from frontend.forms import add_subscription_form, manage_subscriptions
from frontend.savings import savings_calculator

st.set_page_config(
    page_title="SubTrack",
    page_icon="💳",
    layout="wide",
)

css = Path(__file__).with_name("style.css").read_text(encoding="utf-8")
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

brand()

if "message" in st.session_state:
    st.success(st.session_state.pop("message"))

subscriptions = api_request("GET", "/subscriptions")

if subscriptions is None:
    st.stop()

if not isinstance(subscriptions, list):
    st.error("Kunne ikke hente abonnementer.")
    st.stop()

col1, col2, col3 = st.columns(3)

with col1:
    stat_card("Pr. måned", format_price(total_monthly(subscriptions)))

with col2:
    stat_card("Pr. år", format_price(total_yearly(subscriptions)))

with col3:
    stat_card("Abonnementer", str(len(subscriptions)))

overview, add, manage, savings = st.tabs(
    ["Mit overblik", "Tilføj abonnement", "Administrer", "Besparelser"]
)

with overview:
    if not subscriptions:
        st.info("Du har endnu ingen abonnementer. Tilføj dit første abonnement.")

    else:
        st.subheader("Mine abonnementer")

        for sub in subscriptions:
            subscription_card(sub)

        left, right = st.columns(2)

        with left:
            category_overview(subscriptions)

        with right:
            upcoming_payments(subscriptions)

with add:
    add_subscription_form()

with manage:
    manage_subscriptions(subscriptions)

with savings:
    savings_calculator(subscriptions)
