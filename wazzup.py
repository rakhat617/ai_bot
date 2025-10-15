import requests
from utils import WAZZUP_API_TOKEN, WAZZUP_CHANNEL_ID

BASE_URL = "https://api.wazzup24.com/v3"

def send_message(chat_id: str, text: str, channel_id: str, chat_type: str):
    url = f"{BASE_URL}/message"
    headers = {
        "Authorization": f"Bearer {WAZZUP_API_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "chatType": chat_type,
        "channelId": channel_id,
        "chatId": chat_id,
        "text": text
    }
    response = requests.post(url, json=payload, headers=headers)
    print("Wazzup send response:", response.status_code, response.text)
