# Currency Converter

A Python command-line tool that converts an amount between two currencies using ExchangeRate-API. It prints the converted amount and the rate used.

![Currency Converter CLI output with a simulated exchange-rate response](docs/currency-converter-demo.jpg)

## Run locally on Windows

1. Install Python and open PowerShell in the repository root.
2. Run `python -m pip install -r requirements.txt`.
3. Set `EXCHANGE_RATE_API_KEY` to your ExchangeRate-API key for this PowerShell session using `$env:EXCHANGE_RATE_API_KEY = 'paste-your-own-key-here'`.
4. Run `python Project/p.py`. Enter a base currency, a target currency, and an amount. For example, enter `USD`, `PKR`, and `100`.

The screenshot shows the program's terminal output from a test that used a simulated exchange rate. A live conversion requires an API key and internet access.
