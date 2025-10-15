import os
from utils import GEMINI_API_KEY
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.memory import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

# Модель Gemini
MODEL = "models/gemini-2.5-flash"

# Передаём API ключ явно (иначе снова будет ошибка с ADC)
llm = ChatGoogleGenerativeAI(
    model=MODEL,
    google_api_key=GEMINI_API_KEY,
)

# Память чата
history = ChatMessageHistory()

# Оборачиваем модель в RunnableWithMessageHistory
conversation = RunnableWithMessageHistory(
    llm,
    lambda session_id: history,  # можно использовать разные истории по session_id
)

# ID текущей сессии (можно потом сделать уникальным для каждого пользователя)
SESSION_ID = "default_session"

def ask_gemini_with_memory(user_input: str) -> str:
    """Отправляет сообщение в чат с сохранением истории."""
    response = conversation.invoke(
        {"input": user_input},
        config={"configurable": {"session_id": SESSION_ID}},
    )
    # Возвращаем текст модели
    return response.content if hasattr(response, "content") else str(response)
