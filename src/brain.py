"""
The AI brain -- takes a user's spoken question and generates a response.
Uses OpenAI when API key is available, falls back to a simple rule-based
responder so the full voice pipeline works without any API costs.
"""
import os
import datetime

from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """You are a helpful, friendly voice assistant. Keep your responses 
concise (2-3 sentences max) since they will be spoken aloud. Be conversational 
and natural, as if you're talking to a friend. Do not use bullet points, 
numbered lists, or markdown formatting -- just plain spoken language."""


def _use_real_llm():
    if os.environ.get("FORCE_MOCK_LLM") == "1":
        return False
    return bool(os.environ.get("OPENAI_API_KEY"))


def _mock_respond(text):
    """Simple rule-based responses for demo without API key."""
    text_lower = text.lower()

    if any(w in text_lower for w in ["hello", "hi ", "hey", "greet"]):
        return "Hello! I'm your voice assistant. You can ask me anything and I'll do my best to help."

    if any(w in text_lower for w in ["weather", "temperature", "rain", "sunny"]):
        return "I don't have access to live weather data, but I'd suggest checking your weather app for the most accurate forecast."

    if any(w in text_lower for w in ["time", "what time", "clock"]):
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {now}."

    if any(w in text_lower for w in ["date", "what day", "today"]):
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is {today}."

    if any(w in text_lower for w in ["name", "who are you", "what are you"]):
        return "I'm a voice AI assistant built with Python, Whisper for speech recognition, and a language model for understanding. Nice to meet you!"

    if any(w in text_lower for w in ["thank", "thanks"]):
        return "You're welcome! Let me know if there's anything else I can help with."

    if any(w in text_lower for w in ["bye", "goodbye", "see you"]):
        return "Goodbye! Have a great day!"

    if any(w in text_lower for w in ["joke", "funny"]):
        return "Why do programmers prefer dark mode? Because light attracts bugs!"

    if any(w in text_lower for w in ["help", "can you do", "what can you"]):
        return "I can answer questions, tell you the time and date, tell jokes, and have a conversation. Just speak naturally and I'll do my best to help!"

    return f"That's an interesting question about {text_lower.split()[0] if text_lower.split() else 'that'}. In mock mode I have limited responses, but with an OpenAI key I could give you a much better answer."


def _llm_respond(text, conversation_history):
    """Uses OpenAI to generate a response."""
    from langchain_openai import ChatOpenAI
    from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

    messages = [SystemMessage(content=SYSTEM_PROMPT)]
    for role, content in conversation_history:
        if role == "user":
            messages.append(HumanMessage(content=content))
        else:
            messages.append(AIMessage(content=content))
    messages.append(HumanMessage(content=text))

    response = llm.invoke(messages)
    return response.content


def think(text, conversation_history=None):
    """Takes user text, returns assistant response.
    conversation_history: list of (role, content) tuples for context."""
    if conversation_history is None:
        conversation_history = []

    if _use_real_llm():
        mode = "llm"
        response = _llm_respond(text, conversation_history)
    else:
        mode = "mock"
        response = _mock_respond(text)

    return {"response": response, "mode": mode}


if __name__ == "__main__":
    print("=== Brain Test ===\n")

    test_questions = [
        "Hello, how are you?",
        "What time is it?",
        "Tell me a joke",
        "What can you help me with?",
    ]

    for q in test_questions:
        result = think(q)
        print(f"Q: {q}")
        print(f"A: {result['response']} (mode: {result['mode']})\n")