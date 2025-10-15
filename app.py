from flask import Flask, request, jsonify
import requests
from gapi import send_message
from ai import ask_gemini_with_memory

app = Flask(__name__)

BASE_URL = "https://api.wazzup24.com/v3"


# @app.route("/webhook", methods=["POST"])
# def webhook():
#     """
#     Этот маршрут будет получать новые сообщения от Wazzup.
#     """
#     data = request.json
#     print("📩 Входящее сообщение:", data)

#     # Проверяем, что это входящее сообщение
#     messages = data.get("messages", [])
#     for msg in messages:
#         if msg.get("isEcho") == False:
#             channel_id = msg.get("channelId")
#             chat_type = msg.get("chatType")
#             chat_id = msg.get("chatId")
#             text = msg.get("text")
#             print(f"💬 Сообщение от клиента: {text}")

#             # Ответ ИИ
#             ai_reply = ask_gemini_with_memory(text)
#             send_message(chat_id, ai_reply, channel_id, chat_type)

#     return jsonify({"status": "ok"})

@app.route("/webhook/", methods=["POST"])
def webhook():
    data = request.get_json()
    print("🔔 Получено сообщение:", data)
    
    # пример обработки входящего текста
    if data.get("typeWebhook") == "incomingMessageReceived":
        message_data = data["messageData"]
        text_message_data = message_data.get("textMessageData")
        ex_message_data = message_data.get("extendedTextMessageData")
        if text_message_data:
            message = text_message_data["text"]
        if ex_message_data:
            message = ex_message_data["text"]
        sender = data["senderData"]["chatId"]
        print(f"Сообщение от {sender}: {message}")

        ai_reply = ask_gemini_with_memory(message)
        send_message(sender, ai_reply)
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run(port=5000, debug=True)
