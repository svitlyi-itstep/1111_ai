# ГРА "ВГАДАЙ ЧИСЛО"
from google import genai
import random
import time

TRIES = 5
MIN_VALUE = 1
MAX_VALUE = 100

client = genai.Client()

# 1. Програма загадує число
secret = random.randint(MIN_VALUE, MAX_VALUE)

# 2. Користувач отримує можливість вгадати це число
for i in range(TRIES):
    print(f"\n - СПРОБА {i + 1}/{TRIES} -")

    user_number = int(input(f"Вгадай число ({MIN_VALUE} - {MAX_VALUE}): "))

    # 3. Якщо користувач вгадав — програма пише про це
    if user_number == secret:
        print("\nТак, ти вгадав, це число", secret)
        break

    # 4. Якщо користувач не вгадав — програма надає підказку
    else:
        prompt = (f"Загадно число {secret}. Користувач в якості здогадки"
                  f"вказав число {user_number}. Придумай підказку для"
                  f"користувача, яка натякає на те, більше чи менше"
                  f"загадане число та наскільки далеко здогадка користувача"
                  f"від нього. Надавай тільки загальні підказки."
                  f"У відповідь поверни тільки цю підказку.")

        for _ in range(3):
            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt,
                )
            except Exception as e:
                print("Виникла помилка... Пробуємо ще раз.")
                print(e)
                time.sleep(5)
            else:
                break
        else:
            print("Не вдалося дати відповідь...")
            print("Загадане число", secret)
            break
        print(str(response.text))
else:
    print("\nВ тебе скінчилися спроби, це було число ", secret)


'''
    Змінити надану вище програму таким чином, щоб
    підказки до загаданого числа генерувалися ШІ.
    
    Підказка може містити натяк на те, більше чи менше 
    загадане число та наскільки воно далеко від здогадки
    користувача. Натякати на загадне число напряму не можна!

'''