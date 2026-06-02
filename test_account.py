from bot.client import client

try:
    info = client.futures_account_balance()
    print(info)
except Exception as e:
    print("ERROR:", e)
