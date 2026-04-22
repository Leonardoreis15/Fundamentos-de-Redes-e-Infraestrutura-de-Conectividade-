try:
    nome_produto = input("Digite o nome do produto: ")

    preco = float(input(f"Digite o preço do {nome_produto}: R$ "))

    print(f"Produto '{nome_produto}' cadastrado por R$ {preco:.2f}.")

except ValueError:
    print("Preço inválido. Digite apenas números para o valor do produto.")