from bot.client import client

try:
    print(client.futures_time())
except Exception as e:
    print(e)
