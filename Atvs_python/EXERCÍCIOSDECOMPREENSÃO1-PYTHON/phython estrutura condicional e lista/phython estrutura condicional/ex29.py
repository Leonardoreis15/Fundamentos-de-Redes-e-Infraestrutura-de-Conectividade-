
# Leia a distância em Km e a quantidade de litros de gasolina consumidos por um carro em um 
# percurso, calcule o consumo em Km/l e escreva uma mensagem de acordo com a tabela abaixo:  
# consumo = < 8  = mensagem venda o carro 
# consumo entre 8 e 14 =  mensagem Econômico
# consumo maior que 12 = super economico 



distancia_km = float(input("Digite a distância percorrida em Km: "))
litros_consumidos = float(input("Digite a quantidade de litros de gasolina consumidos: "))

# Verifica se os litros consumidos são zero para evitar divisão por zero
if litros_consumidos <= 0:
    print("Erro: A quantidade de litros consumidos deve ser maior que zero.")
else:
    consumo_km_l = distancia_km / litros_consumidos
    print(f"O consumo do carro é: {consumo_km_l:.2f} Km/l")

    # Classifica o consumo e exibe a mensagem
    if consumo_km_l < 8:
        print("Mensagem: Venda o carro!")
    elif consumo_km_l > 14: # Resolvendo o problema de sobreposição, prioriza "Super econômico!" para >14
        print("Mensagem: Super econômico!")
    elif consumo_km_l > 12: # Prioriza "Super econômico!" para >12, mas a condição anterior já pega >14.
        # Assim, esta condição pega 12 < consumo_km_l <= 14.
        print("Mensagem: Super econômico!")
    elif consumo_km_l >= 8: # Esta condição pega 8 <= consumo_km_l <= 12 (já que >12 foi tratado)
        print("Mensagem: Econômico!")
    # Reorganizando a lógica para a tabela dada, tratando a sobreposição para maior clareza e seguir uma prioridade.
    # Vou reescrever o if/elif para ser mais explícito na ordem de prioridade.
    
    # Nova lógica de classificação para a tabela (priorizando as categorias mais "positivas" ou com limites superiores)
    if consumo_km_l > 12: # "maior que 12"
        print("Mensagem: Super econômico!")
    elif consumo_km_l >= 8: # "entre 8 e 14". Como o >12 já foi tratado, isso pega 8 <= consumo_km_l <= 12.
                             # Se a intenção era 8 <= consumo_km_l <= 14 e >12 fosse outro, a tabela é ambígua.
                             # Assumindo que "Super econômico" é para os melhores consumos, ele vem primeiro.
        print("Mensagem: Econômico!")
    else: # consumo_km_l < 8, já que as outras foram tratadas
        print("Mensagem: Venda o carro!")