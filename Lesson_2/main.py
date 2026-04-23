import requests # pip install requests
from languages import available_lang
import os
import json

PARAMS_FILE_PATH = "params.json"

def choose_lang():
    print("Доступні мови:")
    lang_codes = list(available_lang.keys())
    for i, code in  enumerate(lang_codes):
        print(f"{i+1}. {available_lang.get(code)}")
    user_choice = int(input("Оберіть мову: "))

    return lang_codes[user_choice - 1]

def save_params(params):
    with open(PARAMS_FILE_PATH, "w") as file:
        # file.write(str(count))
        json.dump(params, file)

def get_params_from_console():
    return {
        "count": int(input("Скільки фактів хочете побачити? ")),
        "lang": choose_lang()
    }

def get_params_from_file():
    if os.path.exists(PARAMS_FILE_PATH):
        with open(PARAMS_FILE_PATH, "r") as file:
            return json.load(file)
    else: return None

def get_params():
    params = get_params_from_file()
    if params is None or \
            input(f"Ви хочете отримати {params.get('count')} "
                  f"фактів мовою {available_lang.get(params.get('lang'))}? (y/n):") == "n":
        return get_params_from_console()
    else:
        return params

params = get_params()
save_params(params)

url = "https://meowfacts.herokuapp.com/"

# відповідь = запити.отримати(адреса, параметри)
response = requests.get(url, params)

if response.ok:
    facts = response.json().get("data")
    print("Випадкові факти про котів:")
    for fact in facts:
        print("-", fact)
else:
    response.raise_for_status()