# 12 -  O gestor de uma rede de shoppings, precisa contratar um sistema para administrar o 
# estacionamento, a principal função do sistema é calcularTempo(). Considere o valor mínimo de  
# R$9,00 por hora e R$ 1,50 por hora adicional. O principal argumento da função é o tempo 
# utilizado em minutos, a função deve retornar o valor total. Caso o usuário fique no 
# estacionamento por menos de 15 minutos, o tempo utilizado não será cobrado. 


import math

def calcular_valor_estacionamento(minutos_utilizados):
    if minutos_utilizados < 15:
        return 0.00
    
    valor_por_hora_base = 9.00
    valor_por_hora_adicional = 1.50
    
    horas_totais = minutos_utilizados / 60
    
    primeira_hora = 0
    horas_adicionais = 0
    
    if horas_totais <= 1:
        primeira_hora = valor_por_hora_base
        
    else:
        primeira_hora = valor_por_hora_base
        horas_adicionais = math.ceil(horas_totais - 1) * valor_por_hora_adicional
        
    return primeira_hora + horas_adicionais

# Exemplo de uso:
print(calcular_valor_estacionamento(5))
print(calcular_valor_estacionamento(60))
print(calcular_valor_estacionamento(90))
print(calcular_valor_estacionamento(125))