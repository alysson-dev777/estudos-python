class Quarto:
    def __init__(self,estilo,preco,capacidade):
        self.estilo = estilo
        self.preco = preco
        self.capacidade = capacidade
economico = Quarto("Econômico", 120, 2)
executivo = Quarto("Executivo", 200, 3)
luxo = Quarto("Luxo", 350, 4)

def listar_quartos():
    print("Quartos disponíveis:")
    print(f"1. {economico.estilo} - Preço: R${economico.preco:.2f} - Capacidade: {economico.capacidade} pessoas")
    print(f"2. {executivo.estilo} - Preço: R${executivo.preco:.2f} - Capacidade: {executivo.capacidade} pessoas")
    print(f"3. {luxo.estilo} - Preço: R${luxo.preco:.2f} - Capacidade: {luxo.capacidade} pessoas")





def fazer_reserva():
    global reserva_dados
    reserva_dados = {
        "quarto": "",
        "diarias": 0,
        "pessoas": 0,
        "cafe_manha": False,
        "total": 0.0,
    }

    cadastro = input("Possui cadastro? (s/n): ").lower()
    desconto = 0.05 if cadastro == "s" else 0.0

    if cadastro == "s":
        print("Você possui um desconto de 5% em sua reserva.")
    elif cadastro == "n":
        print("Você não possui cadastro. Não há desconto disponível.")
    else:
        print("Resposta inválida. Não há desconto disponível.")

    print("Escolha o quarto desejado:")
    listar_quartos()
    escolha = int(input("Digite o número do quarto desejado: "))
    quartos = {1: economico, 2: executivo, 3: luxo}

    if escolha not in quartos:
        print("Opção de quarto inválida.")
        return

    quarto = quartos[escolha]
    diarias = int(input("Digite o número de diárias: "))
    pessoas = int(input("Digite o número de pessoas: "))

    if pessoas > quarto.capacidade:
        print(f"Número de pessoas excede a capacidade do quarto {quarto.estilo}.")
        return

    if cadastro == "s":
        if diarias >= 9:
            desconto = 0.15
            print("Você possui um desconto de 15% em sua reserva.")
        elif diarias > 5:
            desconto = 0.10
            print("Você possui um desconto de 10% em sua reserva.")

    total = quarto.preco * diarias * (1 - desconto)
    cafe_manha = input("Deseja incluir café da manhã? (s/n): ").lower()
    inclui_cafe = cafe_manha == "s"
    if inclui_cafe:
        total += 25 * diarias * pessoas

    reserva_dados.update({
        "quarto": quarto.estilo,
        "diarias": diarias,
        "pessoas": pessoas,
        "cafe_manha": inclui_cafe,
        "total": total,
    })

    print(f"Total a pagar: R${total:.2f}")


def pagamento():
    global forma_pagamento
    print("Escolha a forma de pagamento:")
    print("1. Cartão de Crédito")
    print("2. Cartão de Débito")
    print("3. Pix")
    print("4. Dinheiro")
    forma_pagamento = int(input("Digite o número da forma de pagamento desejada: "))

    formas = {
        1: "Cartão de Crédito",
        2: "Cartão de Débito",
        3: "Pix",
        4: "Dinheiro",
    }

    if forma_pagamento not in formas:
        print("Forma de pagamento inválida.")
        return

    print(f"Pagamento realizado com {formas[forma_pagamento].lower()}.")
    if forma_pagamento == 3:
        reserva_dados["total"] *= 0.97
        print("Você recebeu um desconto de 3% no valor total da reserva.")


def resumo():
    print("Resumo da reserva:")
    print(f"Quarto escolhido: {reserva_dados['quarto']}")
    print(f"Número de diárias: {reserva_dados['diarias']}")
    print(f"Número de pessoas: {reserva_dados['pessoas']}")
    print(f"Café da manhã incluído: {'Sim' if reserva_dados['cafe_manha'] else 'Não'}")
    print(f"Total a pagar: R${reserva_dados['total']:.2f}")

    formas = {
        1: "Cartão de Crédito",
        2: "Cartão de Débito",
        3: "Pix",
        4: "Dinheiro",
    }
    print(f"Forma de pagamento: {formas.get(forma_pagamento, 'Inválida')}")


print("Bem-vindo ao Hotel Python!")
reserva = input("Deseja fazer uma reserva? (s/n): ")
if reserva.lower() == "s":
    fazer_reserva()
    pagamento()
    resumo()
else:
    print("Obrigado por visitar o Hotel Python. Até a próxima!")
    exit()






