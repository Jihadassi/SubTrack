from datetime import date

from flask import Flask, request

from backend.database import (
    create_subscription,
    delete_subscription,
    get_subscription,
    get_subscriptions,
    init_db,
    update_subscription,
)

app = Flask(__name__)

init_db()

CATEGORIES = [
    "Streaming",
    "Musik",
    "Gaming",
    "Fitness",
    "Mobil og internet",
    "Software",
    "Forsikring",
    "Andet",
]


def validate_subscription(data: object) -> dict:
    if not isinstance(data, dict):
        raise ValueError("Ugyldige oplysninger.")

    name = data.get("name")
    category = data.get("category")
    price = data.get("price")
    interval = data.get("interval")
    next_payment = data.get("next_payment")

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Indtast et navn.")

    if category not in CATEGORIES:
        raise ValueError("Vælg en gyldig kategori.")

    if type(price) is not int or price <= 0:
        raise ValueError("Prisen skal være større end 0.")

    if interval not in ("monthly", "yearly"):
        raise ValueError("Vælg et gyldigt betalingsinterval.")

    if not isinstance(next_payment, str):
        raise ValueError("Indtast en gyldig betalingsdato.")

    try:
        next_payment = date.fromisoformat(next_payment).isoformat()
    except ValueError:
        raise ValueError("Indtast en gyldig betalingsdato.") from None

    return {
        "name": name.strip(),
        "category": category,
        "price": price,
        "interval": interval,
        "next_payment": next_payment,
    }


@app.get("/subscriptions")
def subscriptions():
    return get_subscriptions(), 200


@app.get("/subscriptions/<int:subscription_id>")
def subscription(subscription_id: int):
    result = get_subscription(subscription_id)

    if result is None:
        return {"error": "Abonnementet findes ikke."}, 404

    return result, 200


@app.post("/subscriptions")
def add_subscription():
    try:
        data = validate_subscription(request.get_json(silent=True))
    except ValueError as error:
        return {"error": str(error)}, 400

    subscription_id = create_subscription(**data)

    if subscription_id is None:
        return {"error": "Abonnementet kunne ikke oprettes."}, 500

    result = get_subscription(subscription_id)

    if result is None:
        return {"error": "Abonnementet kunne ikke hentes."}, 500

    return result, 201


@app.put("/subscriptions/<int:subscription_id>")
def edit_subscription(subscription_id: int):
    try:
        data = validate_subscription(request.get_json(silent=True))
    except ValueError as error:
        return {"error": str(error)}, 400

    updated = update_subscription(subscription_id, **data)

    if not updated:
        return {"error": "Abonnementet findes ikke."}, 404

    result = get_subscription(subscription_id)

    if result is None:
        return {"error": "Abonnementet findes ikke."}, 404

    return result, 200


@app.delete("/subscriptions/<int:subscription_id>")
def remove_subscription(subscription_id: int):
    deleted = delete_subscription(subscription_id)

    if not deleted:
        return {"error": "Abonnementet findes ikke."}, 404

    return "", 204


if __name__ == "__main__":
    app.run()
