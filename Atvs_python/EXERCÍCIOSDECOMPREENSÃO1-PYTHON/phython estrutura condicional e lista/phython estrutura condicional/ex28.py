# Uma empresa vende o mesmo produto para quatro diferentes estados. Cada estado possui uma 
# taxa diferente de imposto sobre o produto (MG 7%; SP 12%; RJ 15%; MS 8%). Crie um programa 
# em que o usuário entre com o valor e o estado destino do produto e o programa retorne o preço 
# final do produto acrescido do imposto do estado em que ele será vendido. Se o estado digitado 
# não for válido, mostrar uma mensagem de erro.  


valor_produto = float(input("Digite o valor do produto: R$ "))
estado_destino = input("Digite o estado de destino em maiúsculo (MG, SP, RJ, MS): ")

taxa_imposto = 0
estado_valido = True

if estado_destino == 'MG':
    taxa_imposto = 0.07 # 7%
elif estado_destino == 'SP':
    taxa_imposto = 0.12 # 12%
elif estado_destino == 'RJ':
    taxa_imposto = 0.15 # 15%
elif estado_destino == 'MS':
    taxa_imposto = 0.08 # 8%
else:
    estado_valido = False
    print("Erro: Estado de destino inválido.")

if estado_valido:
    preco_final = valor_produto * (1 + taxa_imposto)
    print(f"O preço final do produto para {estado_destino} é: R$ {preco_final:}")