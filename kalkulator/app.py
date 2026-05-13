from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_URL = "https://api.nbp.pl/api/exchangerates/tables/C?format=json"

def get_rates():
    response = requests.get(API_URL)
    data = response.json()[0]
    date = data["effectiveDate"]

    rates = {item["code"]: item["ask"] for item in data["rates"]}
    return rates, date

FLAGS = {
    "USD": "🇺🇸",
    "AUD": "🇦🇺",
    "CAD": "🇨🇦",
    "EUR": "🇪🇺",
    "HUF": "🇭🇺",
    "CHF": "🇨🇭",
    "GBP": "🇬🇧",
    "JPY": "🇯🇵",
    "CZK": "🇨🇿",
    "DKK": "🇩🇰",
    "NOK": "🇳🇴",
    "SEK": "🇸🇪",
    "XDR": "🌐"
}

@app.route("/", methods=["GET", "POST"])
def index():
    rates, date = get_rates()
    result = None
    selected_rate = None
    selected_flag = None

    if request.method == "POST":
        code = request.form["currency"]
        amount = float(request.form["amount"])
        selected_rate = rates[code]
        selected_flag = FLAGS.get(code, "🏳️")
        result = f"{amount * selected_rate:,.2f}".replace(",", " ").replace(".", ",")

    return render_template(
        "index.html",
        rates=rates,
        result=result,
        date=date,
        selected_rate=selected_rate,
        selected_flag=selected_flag
    )

if __name__ == "__main__":
    app.run(debug=True)
