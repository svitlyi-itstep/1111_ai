import tkinter as tk

FONT = ("Comic Sans MS", 40, "bold")
LABEL_FONT = ("Comic Sans MS", 24, "bold")

def print_message(message):
    info_label.config(text=message)

def get_field_as_list():
    field = [[ "" for _ in range(3) ] for _ in range(3)]
    for i in range(9):
        field[i // 3][i % 3] = buttons[i].cget("text")
    return field

def onclick(i):
    if buttons[i].cget("text") != "":
        return
    buttons[i].config(text="X")
    print(get_field_as_list())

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