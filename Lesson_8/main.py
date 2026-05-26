import time
from google import genai
import tkinter as tk
from google.genai.errors import ServerError

client = genai.Client()

FONT = ("Comic Sans MS", 40, "bold")
LABEL_FONT = ("Comic Sans MS", 24, "bold")

def print_message(message):
    info_label.config(text=message)

def get_field_as_list():
    return [cell.cget("text") for cell in buttons]

def onclick(i):
    if buttons[i].cget("text") != "":
        return
    buttons[i].config(text="X")

    prompt = (f"Ти граєш у Хрестики-нолики. "
              f"Поточний стан поля: {get_field_as_list()}. "
              f"Кожні 3 елементи списку - це один рядок. "
              f"Ти ходиш ноликами. Поверни свій хід у вигляді"
              f" індексу клітини, куди треба поставити нолик (від 0 до 8). "
              f"Відповідь має бути одним числом. Окрім індексу більше нічого не пиши."
              f"Зайняті клітинки змінювати не можна.")

    print(prompt)

    response = None
    for attempt in range(3):
        if attempt != 0:
            print(f"Спроба №{attempt + 1}")
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
        except ServerError as e:
            print(f"Виникла помилка: {e}")
            time.sleep(10)
        else:
            break

    if response is None:
        raise Exception("Не вдалося отримати відповідь ШІ.")
    print(str(response.text))
    ai_move = int(response.text)
    buttons[ai_move].config(text="O")

window = tk.Tk()
window.title("Tic-tac-toe")

info_label = tk.Label(text="Ходить X", font=LABEL_FONT)
info_label.pack()

field_frame = tk.Frame(window)
field_frame.pack()

buttons = []
for i in range(9):
    btn = tk.Button(field_frame, text=f"", font=FONT, width=4, height=1, command=lambda x=i:onclick(x))
    btn.grid(row=i // 3, column=i % 3)
    buttons.append(btn)

window.mainloop()