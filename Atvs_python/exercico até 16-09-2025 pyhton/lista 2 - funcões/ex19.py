# 19 -  Elabore uma função que receba a distância em Km e a quantidade de litros de gasolina 
# consumidos por um carro em um percurso, calcule o consumo em Km/l e escreva uma 
# mensagem de acordo com a tabela abaixo:  



def consumo_combustivel(distancia_km, litros_consumidos):
    if litros_consumidos <= 0:
        return "Erro: A quantidade de litros deve ser maior que zero."
    
    consumo = distancia_km / litros_consumidos
    
    if consumo < 8:
        return f"Consumo: {consumo:.2f} Km/l - Gasta muito!"
    elif 8 <= consumo <= 15:
        return f"Consumo: {consumo:.2f} Km/l - Econômico!"
    else:
        return f"Consumo: {consumo:.2f} Km/l - Super econômico!"

# Exemplos de uso:
print(consumo_combustivel(100, 10))
print(consumo_combustivel(100, 5))
print(consumo_combustivel(100, 20))