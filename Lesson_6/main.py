import tkinter as tk
from google import genai # pip install google-genai

client = genai.Client()

def onclick():
    # Отримання тексту з поля для введення
    user_prompt = prompt_entry.get()

    if not user_prompt: return

    prompt = (f"Виконай запит користувача: {user_prompt}\n"
              f"Відповідай коротко.\n"
              f"Заміни кожне третє слово на варіацію слова"
              f"нявк (нявк, мяу, meow, мявк та подібне).")

    # Доступні моделі:
    # - gemini-3-flash-preview
    # - gemini-2.5-flash

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt,
    )
    # Зміна тексту у Label
    response_label.config(text=str(response.text))
    prompt_entry.delete(0, "end")

window = tk.Tk()
window.title("Візуальний асистент")
window.geometry("300x400")

response_label = tk.Label(text="Response")
response_label.pack()

prompt_btn = tk.Button(text="Відправити", command=onclick)
prompt_btn.pack(side="bottom", fill="x")

prompt_entry = tk.Entry()
prompt_entry.pack(side="bottom", fill="x")

window.mainloop()