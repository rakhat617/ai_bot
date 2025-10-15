import requests
from utils import API_URL, MEDIA_URL, ID_INSTANCE, API_TOKEN_INSTANCE

url = f"{API_URL}/waInstance{ID_INSTANCE}/sendMessage/{API_TOKEN_INSTANCE}"

def send_message(chat_id, message):
    payload = {
        "chatId": chat_id, 
        "message": message
    }
    headers = {
        'Content-Type': 'application/json'
    }

    response = requests.post(url, json=payload, headers=headers)

    print("Green api send response:", response.status_code, response.text)