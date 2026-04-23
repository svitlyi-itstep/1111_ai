from google import genai # pip install google-genai
from rich.console import Console # pip install rich
from rich.markdown import Markdown
from colorama import just_fix_windows_console

just_fix_windows_console()
client = genai.Client()
console = Console()

print(" -- ШІ-асистента запущено!\n")
while True:
    user_prompt = input(" > ")

    prompt = (f"Виконай запит користувача: {user_prompt}\n"
              f"Заміни кожне третє слово на варіацію слова"
              f"нявк (нявк, мяу, meow, мявк та подібне).")

    if user_prompt.lower() == "exit":
        break

    # Доступні моделі:
    # - gemini-3-flash-preview
    # - gemini-2.5-flash

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt,
    )

    print(response.text)

    print("\n   ══════   \n")

    console.print(
        Markdown(str(response.text))
    )
