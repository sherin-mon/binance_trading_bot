from bot.client import client

try:
    print(client.futures_ping())
    print("Connected")
except Exception as e:
    print(e)
