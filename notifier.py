import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

import requests
from config import BOT_TOKEN, CHAT_ID

def kirim_pesan(pesan):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": pesan
    }

    response = requests.post(url, data=data)
    print("STATUS CODE:", response.status_code)
    print("RESPONSE:", response.text)

def cek_update():
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
    response = requests.get(url)
    print(response.text)