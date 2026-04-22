# 12 - Crie uma função que receba uma lista como argumento, 
# os valores da lista devem ser numéricos, por fim retorne a média desses valores.


lista_de_notas = [8, 9, 7, 6]

def calcular_media(lista_de_num):
  
    soma_num = 0

    for numero in lista_de_num:
        soma_num = soma_num + numero
        
    quantidade_de_numeros = len(lista_de_num)
    
    media = soma_num / quantidade_de_numeros
    return media


media_final = calcular_media(lista_de_notas)


print(f"A média dos valores da lista é: {media_final}")