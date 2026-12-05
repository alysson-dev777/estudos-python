import json

def salvar_pet(pet):
    with open("save.json", "w", encoding="utf-8") as arquivo:
        json.dump(pet, arquivo, indent=4, ensure_ascii=False)

def carregar_pet():
    try:
        with open("save.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)

    except FileNotFoundError:
        return None