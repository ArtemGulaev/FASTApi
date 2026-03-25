import requests
from core.config import settings

def get_rates():
    response = requests.get(settings.currency_api_url)
    return response.json()["rates"]


def convert_currency(from_currency: str, to_currency: str, amount: float):
    rates = get_rates()

    from_currency = from_currency.upper()
    to_currency = to_currency.upper()

    if from_currency not in rates or to_currency not in rates:
        return {"error": "Неверный код валюты"}

    amount_in_usd = amount / rates[from_currency]
    result = amount_in_usd * rates[to_currency]

    return {
        "from": from_currency,
        "to": to_currency,
        "amount": amount,
        "result": round(result, 2)
    }