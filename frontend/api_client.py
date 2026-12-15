import os

import httpx
import streamlit as st

API_URL = os.getenv("API_URL", "http://127.0.0.1:5000")


def api_request(method: str, endpoint: str, data: dict | None = None):
    try:
        response = httpx.request(
            method,
            f"{API_URL}{endpoint}",
            json=data,
            timeout=5,
        )

        response.raise_for_status()

        if response.status_code == 204:
            return True

        return response.json()

    except httpx.HTTPStatusError as error:
        try:
            message = error.response.json().get("error", "Der opstod en fejl.")
        except ValueError:
            message = "Der opstod en fejl."

        st.error(message)

    except httpx.RequestError:
        st.error("Kunne ikke forbinde til serveren. Prøv igen senere.")

    return None
