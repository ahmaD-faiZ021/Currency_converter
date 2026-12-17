import os

import requests


def convert_currency(api_key, base_currency, target_currency, amount):
    url = (
        f"https://v6.exchangerate-api.com/v6/{api_key}/pair/"
        f"{base_currency}/{target_currency}/{amount}"
    )
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except (requests.exceptions.RequestException, ValueError):
        print("Could not retrieve the exchange rate. Check the API key, currency codes, and connection.")
        return

    if data.get("result") != "success":
        print("The exchange-rate service could not complete the conversion.")
        return

    converted_amount = data["conversion_result"]
    rate = data["conversion_rate"]
    print("-" * 30)
    print(f"Base: {amount} {base_currency}")
    print(f"Target: {converted_amount:.2f} {target_currency}")
    print(f"Exchange Rate: 1 {base_currency} = {rate} {target_currency}")
    print("-" * 30)


if __name__ == "__main__":
    api_key = os.environ.get("EXCHANGE_RATE_API_KEY")
    if not api_key:
        raise SystemExit("Set EXCHANGE_RATE_API_KEY before running the converter.")

    print("=== Real-Time Currency Converter ===")
    base = input("Enter base currency (e.g., USD, PKR): ").strip().upper()
    target = input("Enter target currency (e.g., EUR, GBP): ").strip().upper()
    try:
        amount = float(input(f"Enter amount in {base}: "))
    except ValueError:
        print("Invalid input. Please enter a numerical amount.")
    else:
        convert_currency(api_key, base, target, amount)
