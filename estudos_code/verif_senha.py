def validar_senha(senha):
    if len(senha) < 8:
        print("A senha deve ter pelo menos 8 caracteres.")
    if len(senha) != 0 and not any(char.upper() for char in senha):
        print("A senha deve conter pelo menos uma letra maiúscula.")
    if len(senha) != 0 and not any(char.isdigit() for char in senha):
        print("A senha deve conter pelo menos um número.")
    if len(senha) != 0 and not any(char in "!@#$%&*" for char in senha):
        print("A senha deve conter pelo menos um caractere especial.")
    else:
        print("Senha válida!")





senha = input("Digite uma senha: ")
validar_senha(senha)
print("Senha cadastrada com sucesso!")
