#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import sys
import time
from datetime import datetime
from dotenv import load_dotenv

try:
    from openai import OpenAI
except ImportError:
    print("Встановіть бібліотеки: pip install openai python-dotenv")
    sys.exit(1)

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY", "")
MODEL = os.getenv("MODEL_NAME", "gpt-5-mini")
SYSTEM_PROMPT_PATH = os.path.join(os.path.dirname(__file__), "system_prompt.txt")
LOG_PATH = os.path.join(os.path.dirname(__file__), "..", "output.txt")

if not API_KEY:
    print("Помилка: не знайдено OPENAI_API_KEY у .env")
    sys.exit(1)

client = OpenAI(api_key=API_KEY)

def read_system_prompt():
    try:
        with open(SYSTEM_PROMPT_PATH, "r", encoding="utf-8") as f:
            return f.read()
    except Exception:
        return "You are a helpful assistant. Reply in Ukrainian."

def append_log(role, text):
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{ts}] {role.upper()}: {text}\n")

def print_help():
    print("Команди:")
    print("/reset — очистити контекст")
    print("/exit — вийти з програми")

def main():
    system_prompt = read_system_prompt()
    messages = [{"role": "system", "content": system_prompt}]

    print("ХлібМаршрут GPT-бот. Введіть запит (українською).")
    print_help()

    while True:
        try:
            user_input = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nВихід.")
            break

        if not user_input:
            continue

        if user_input == "/exit":
            print("Вихід.")
            break

        if user_input == "/reset":
            messages = [{"role": "system", "content": system_prompt}]
            print("Контекст очищено.")
            append_log("system", "RESET CONTEXT")
            continue

        # Normal message
        messages.append({"role": "user", "content": user_input})
        append_log("user", user_input)

        try:
            resp = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                #temperature=0.3,
            )
            answer = resp.choices[0].message.content.strip()
        except Exception as e:
            answer = f"Сталася помилка виклику моделі: {e}"

        print(answer)
        append_log("assistant", answer)

        # Keep conversation concise
        if len(messages) > 16:
            # retain system + last user + last assistant
            messages = [messages[0]] + messages[-4:]

if __name__ == "__main__":
    main()
