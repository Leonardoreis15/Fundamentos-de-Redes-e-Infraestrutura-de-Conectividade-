# Escrever um programa que leia o código do produto escolhido do cardápio de uma lanchonete 
# e a quantidade. O programa deve calcular o valor a ser pago por aquele lanche. Considere que a 
# cada execução somente será calculado um pedido. O cardápio da lanchonete segue o padrão 
# abaixo:

# Especificação | Código | Preço
# Hot Dog  | 100 | 1.20 
# Bauru | 101 | 1.30
# X-Salada | 102 | 1.50  
# X-BACON | 103 | 1.20  
# X-Burguer | 104 | 17.00 
# Suco de Laranja | 105 | 9.50
# Refrigerante | 106 | 6.00  

print("Cardápio:")
print("Código | Especificação     | Preço")
print("---------------------------------")
print("100    | Hot Dog           | R$ 1.20")
print("101    | Bauru             | R$ 1.30")
print("102    | X-Salada          | R$ 1.50")
print("103    | X-BACON           | R$ 1.20")
print("104    | X-Burguer         | R$ 17.00")
print("105    | Suco de Laranja   | R$ 9.50")
print("106    | Refrigerante      | R$ 6.00")

codigo = int(input("Digite o código do produto: "))
quantidade = int(input("Digite a quantidade: "))

preco_unitario = 0.0
especificacao = ""

if quantidade <= 0:
        print("A quantidade deve ser um valor positivo.")
else:
    if codigo == 100:
            preco_unitario = 1.20
            especificacao = "Hot Dog"
    elif codigo == 101:
            preco_unitario = 1.30
            especificacao = "Bauru"
    elif codigo == 102:
            preco_unitario = 1.50
            especificacao = "X-Salada"
    elif codigo == 103:
            preco_unitario = 1.20
            especificacao = "X-BACON"
    elif codigo == 104:
            preco_unitario = 17.00
            especificacao = "X-Burguer"
    elif codigo == 105:
            preco_unitario = 9.50
            especificacao = "Suco de Laranja"
    elif codigo == 106:
            preco_unitario = 6.00
            especificacao = "Refrigerante"
    else:
            print("Código de produto inválido.")

    if preco_unitario > 0: 
            valor_total = preco_unitario * quantidade
            print(f"Você pediu {quantidade}x {especificacao}.")
            print(f"O valor total a ser pago é: R$ {valor_total:.2f}")

