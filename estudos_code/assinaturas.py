####planos
basico = 19.90
padrao = 39.90
premium = 59,90	

adicional = 9.90

escolha = input("Já é assinante? (sim ou não)  ")
if escolha == "sim":
    print("Bem-vindo de volta!")
elif escolha == "não":
    print("Bem-vindo! Vamos escolher um plano para você. e concededemos um desconto de 10%")
desconto = 0.10
escolha1 = input("Qual plano deseja assinar? (  1: basico, 2: padrao ou 3: premium)  ") 

if escolha1 == "1":
    print(f"Você escolheu o plano básico, o valor é R${basico:.2f} e permite 1 usuário.")
    tempo = int(input("Quanto tempo deseja assinar? (1, 3, 6 ou 12 meses)  "))

    if escolha == "não":
        basico_desc = basico - (basico * desconto)
        print(f"Você escolheu o plano básico, o valor é R${basico_desc:.2f} e permite 1 usuário.Com o tempo de assinatura de {tempo} meses, o valor total é R${basico_desc * tempo:.2f}.")
    else:
        print(f"Você escolheu o plano básico, o valor é R${basico:.2f} e permite 1 usuário.Com o tempo de assinatura de {tempo} meses, o valor total é R${basico * tempo:.2f}.")

elif escolha1 == "2":
    print(f"Você escolheu o plano padrão, o valor é R${padrao:.2f} e permite 3 usuários.")
    usuarios = int(input("Quantos usuários deseja adicionar? (1, 2 ou 3)  "))
    tempo = int(input("Quanto tempo deseja assinar? (1, 3, 6 ou 12 meses)  "))
    if escolha == "não":
        padrao_desc = padrao - (padrao * desconto)
        print(f"Você escolheu o plano padrão, o valor é R${padrao_desc:.2f} e permite 3 usuários.Com o tempo de assinatura de {tempo} meses, o valor total é R${padrao_desc * tempo:.2f}.")
    else:
        print(f"Você escolheu o plano padrão, o valor é R${padrao:.2f} e permite 3 usuários.Com o tempo de assinatura de {tempo} meses, o valor total é R${padrao * tempo:.2f}.")
elif escolha1 == "3":
    print(f"Você escolheu o plano premium, o valor é R${premium:.2f} e permite 5 usuários.")
    usuarios = int(input("Quantos usuários deseja adicionar? (1, 2, 3, 4 ou 5)  "))
    tempo = int(input("Quanto tempo deseja assinar? (1, 3, 6 ou 12 meses)  "))
    if escolha == "não":
        premium_desc = premium - (premium * desconto)
        print(f"Você escolheu o plano premium, o valor é R${premium_desc:.2f} e permite 5 usuários.Com o tempo de assinatura de {tempo} meses, o valor total é R${premium_desc * tempo:.2f}.")
    else:
        print(f"Você escolheu o plano premium, o valor é R${premium:.2f} e permite 5 usuários.Com o tempo de assinatura de {tempo} meses, o valor total é R${premium * tempo:.2f}.")







