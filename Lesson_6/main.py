import tkinter as tk
from google import genai # pip install google-genai
from rules import rules_list
from tkinter import scrolledtext

client = genai.Client()

def print_message(message, tag="response"):
    response_scrolledtext.config(state="normal")
    response_scrolledtext.insert("end", message + "\n\n", tag)
    response_scrolledtext.config(state="disabled")
    response_scrolledtext.see("end")

def onclick():
    # Отримання тексту з поля для введення
    user_prompt = prompt_entry.get()

    if not user_prompt: return
    print_message(user_prompt, "prompt")

    prompt = (f"Виконай запит користувача: {user_prompt}\n"
              f"При формуванні відповіді слідуй наступним правилам: \n"
              f"{'\n'.join(rules_list)}\n")

    # Доступні моделі:
    # - gemini-3-flash-preview
    # - gemini-2.5-flash

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt,
    )
    # Зміна тексту у Label
    # response_label.config(text=str(response.text))
    print_message(str(response.text), "response")

    prompt_entry.delete(0, "end")

window = tk.Tk()
window.title("Візуальний асистент")
window.geometry("300x400")

response_label = tk.Label(text="Response")
response_label.pack()

response_scrolledtext = scrolledtext.ScrolledText(height=20,
                        wrap=tk.WORD, state="disabled")
response_scrolledtext.pack()
response_scrolledtext.tag_config("prompt", foreground="green")


prompt_btn = tk.Button(text="Відправити", command=onclick)
prompt_btn.pack(side="bottom", fill="x")

prompt_entry = tk.Entry()
prompt_entry.pack(side="bottom", fill="x")

window.mainloop()
