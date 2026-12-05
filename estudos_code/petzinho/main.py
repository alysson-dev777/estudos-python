from memory import salvar_pet, carregar_pet

pet = carregar_pet()
if pet is None:
    pet  = {
    "nome": "",
    "saude": 100,
    "fome": 50,
    "felicidade": 80,
    "energia": 90,
    "moedas": 200,
    "idade": 3
}

def criar_pet():
    pet["nome"] = input("Digite o nome do seu pet: ")
    print(f"Bem-vindo, {pet['nome']}! Seu pet foi criado com sucesso.")
    salvar_pet(pet)
def exibir_status(pet):
    print(f"Nome: {pet['nome']}")
    print(f"Saúde: {pet['saude']}")
    print(f"Fome: {pet['fome']}")
    print(f"Felicidade: {pet['felicidade']}")
    print(f"Energia: {pet['energia']}")
    print(f"Moedas: {pet['moedas']}")
    print(f"Idade: {pet['idade']} anos")
    salvar_pet(pet)
def alimentar_pet(pet):
    if pet["fome"] < 100:
        pet["fome"] += 10
        pet["moedas"] -= 5
        print(f"{pet['nome']} foi alimentado! Fome: {pet['fome']}, Moedas: {pet['moedas']}")
    else:
        print(f"{pet['nome']} não está com fome.")
def brincar_com_pet(pet):
    if pet["energia"] > 0:
        pet["felicidade"] += 10
        pet["energia"] -= 10
        print(f"{pet['nome']} brincou! Felicidade: {pet['felicidade']}, Energia: {pet['energia']}")
    else:
        print(f"{pet['nome']} está cansado e não quer brincar.")
def dormir_pet(pet):
    if pet["energia"] < 100:
        pet["energia"] += 20
        print(f"{pet['nome']} dormiu! Energia: {pet['energia']}")
    else:
        print(f"{pet['nome']} não está cansado.")
def carinho_pet(pet):
    if pet["felicidade"] < 100:
        pet["felicidade"] += 5
        print(f"{pet['nome']} recebeu carinho! Felicidade: {pet['felicidade']}")
    else:
        print(f"{pet['nome']} já está muito feliz.")
def trabalhar_pet(pet):
    pet["moedas"] += 10
    pet["energia"] -= 5
    print(f"{pet['nome']} trabalhou! Moedas: {pet['moedas']}, Energia: {pet['energia']}")
def passar_tempo(pet):
    pet["saude"] -= 5
    pet["fome"] -= 5
    pet["felicidade"] -= 5
    pet["energia"] -= 5
    print(f"{pet['nome']} envelheceu! Idade: {pet['idade']}, Saúde: {pet['saude']}, Fome: {pet['fome']}, Felicidade: {pet['felicidade']}, Energia: {pet['energia']}")
def verificar_status(pet):
    if pet["saude"] <= 0:
        print(f"{pet['nome']} está doente e precisa de cuidados!")
    if pet["fome"] <= 0:
        print(f"{pet['nome']} está com muita fome!")
    if pet["felicidade"] <= 0:
        print(f"{pet['nome']} está triste e precisa de atenção!")
    if pet["energia"] <= 0:
        print(f"{pet['nome']} está exausto e precisa descansar!")

    salvar_pet(pet)
def menu():
    while True:
        print("\nMenu:")
        print("1. Exibir status do pet")
        print("2. Alimentar o pet")
        print("3. Brincar com o pet")
        print("4. Dormir o pet")
        print("5. Dar carinho ao pet")
        print("6. Trabalhar com o pet")
        print("7. Passar tempo")
        print("8. Sair")

        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            exibir_status(pet)
        elif escolha == "2":
            alimentar_pet(pet)
        elif escolha == "3":
            brincar_com_pet(pet)
        elif escolha == "4":
            dormir_pet(pet)
        elif escolha == "5":
            carinho_pet(pet)
        elif escolha == "6":
            trabalhar_pet(pet)
        elif escolha == "7":
            passar_tempo(pet)
            verificar_status(pet)
        elif escolha == "8":
            print(f"Saindo do jogo. Até logo, {pet['nome']}!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    if pet["nome"] == "":
        criar_pet()
    else:
        print(f"Bem-vindo de volta, {pet['nome']}!")

    menu()