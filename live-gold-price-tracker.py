import requests
url = "https://api.gold-api.com/price/XAU"

response = requests.get(url)
print(response.status_code)
data = response.json()
print(type(data))
print(data)
print(data["name"])
print(data["price"])
print(data["symbol"])
print(data["updatedAtReadable"])

gold_url = "https://api.gold-api.com/price/XAU"
rates_url = "https://open.er-api.com/v6/latest/USD"
try:
    gold_response = requests.get(gold_url)
    gold_response = requests.get(gold_url, timeout=10)
    gold_data = gold_response.json()
    ounce_usd = gold_data["price"]
    rates_response = requests.get(rates_url, timeout=10)
    rates_data = rates_response.json()
    try_rate = rates_data["rates"]["TRY"]
    iqd_rates = rates_data["rates"]["IQD"]
    gram_24K_usd= ounce_usd /31.1035
    gram_21K_usd = gram_24K_usd * (21/24)
    gram_24K_try = gram_24K_usd * try_rate
    gram_21K_try = gram_21K_usd *try_rate
    gram_24K_iqd = gram_24K_usd * iqd_rates
    gram_21K_iqd =gram_21K_usd * iqd_rates
    print("Live Gold Tracker")
    print("Ounce(USD):", round(ounce_usd, 2))
    print("24K Gram(USD):", round(gram_24K_usd, 2))
    print("21K Gram (USD):", round(gram_21K_usd, 2))
    print("---------------------------")
    print("24K Gram (TRY):", round(gram_24K_try, 2))
    print("21K Gram (TRY):", round(gram_21K_try, 2))
    print("---------------------------")
    print("24K Gram (IQD):", round(gram_24K_iqd,2))
    print("21K Gram (IQD):", round(gram_21K_iqd, 2))

except requests.exceptions.RequestException as e:
    print("Network/API error:", e)
except KeyError as e:
    print("Unexpected json structure, missing key:", e)