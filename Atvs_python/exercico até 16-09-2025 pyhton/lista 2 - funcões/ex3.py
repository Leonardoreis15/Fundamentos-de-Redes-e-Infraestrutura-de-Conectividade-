# Faça uma função que receba 3 números inteiros como parâmetro, representando horas, 
# minutos e segundos, e os converta em segundos.  

def converter_para_segundos(horas, minutos, segundos):
    total_segundos = (horas * 3600) + (minutos * 60) + segundos
    return total_segundos


print(converter_para_segundos(1, 15, 30))
