from google import genai
from rich.console import Console
from rich.markdown import Markdown
from colorama import just_fix_windows_console
from rules import rules_list
import os
import json

just_fix_windows_console()
console = Console()
client = genai.Client()

HISTORY_FILE_PATH = "history.json"
HISTORY_LIMIT = 10

def load_history():
    if os.path.exists(HISTORY_FILE_PATH):
        with open(HISTORY_FILE_PATH, "r") as file:
            return json.load(file)
    else: return []

def save_history(history):
    with open(HISTORY_FILE_PATH, "w") as file:
        json.dump(history, file)

history = load_history()
name = "Невідомо"
age = "Невідомо"

print(" — ШІ-асистента запущено!\n")
while True:
    user_prompt = input(" Введіть свій запит: ")

    if user_prompt.lower() in ["exit", "quit", "stop"]:
        break

    prompt = (f"Оброби запит користувача: {user_prompt}.\n"
             f"При формуванні відповіді слідуй наступним правилам: \n"
              f"{'\n'.join(rules_list)}\n"
              # f"Історія попередніх повідомлень: {history}\n"
              f"Користувача звати: {name}, його вік: {age}\n")

    # Доступні моделі:
    # - gemini-3-flash-preview
    # - gemini-2.5-flash

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    response_text = str(response.text).removeprefix("```json") \
                        .removesuffix("```")
    response_json = json.loads(response_text)
    answer, name, age = (response_json["answer"],
                         response_json["name"], response_json["age"])

    history.append({"prompt": user_prompt, "response": answer})
    # Залишаємо тільки останні 10 запитів
    history = history[-HISTORY_LIMIT:]
    save_history(history)

    print("\n")
    # print(response.text)
    console.print(
        Markdown(answer)
    )