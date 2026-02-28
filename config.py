BOT_TOKEN = "8712469263:AAFK1raU39Xb9N-rA1-XEy8v3bgsWwjrUTE"
CHAT_ID = "1235548067"
import requests
from config import BOT_TOKEN, CHAT_ID

def kirim_pesan(pesan):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": pesan
    }

    response = requests.post(url, data=data)
    print("Response:", response.text)