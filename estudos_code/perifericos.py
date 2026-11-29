teclado = int(89.90)
estoque_teclado = 15
frete = 20 

item = int(input("Qual quantidade deseja?  "))

if item > estoque_teclado:
    print("Quantidade indisponível em estoque.")

pedido = teclado * item

if pedido > 250:
    print("Pedido acima de R$ 250,00, você recebe frete gratis.")
elif pedido <= 250:
    print(f"O valor do pedido é R$ {pedido:.2f}, o frete é de R$20,00.")

total = pedido + frete 
pagamento = input("Deseja pagar com cartão, dinheiro ou pix?  ")
if pagamento == "cartão":
    print(f"Pagamento de R${total:.2f} realizado com cartão.")
elif pagamento == "dinheiro":
    print(f"Pagamento de R${total:.2f} realizado em dinheiro.")
else:
    desconto = pedido * 0.05
    print(f"Pagamento realizado via pix, desconto aplicado valor total R${desconto + frete:.2f}")        






