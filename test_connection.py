from bot.client import client

try:
    account = client.futures_account()
    print("Connected Successfully")
except Exception as e:
    print("Connection Failed")
    print(e)
