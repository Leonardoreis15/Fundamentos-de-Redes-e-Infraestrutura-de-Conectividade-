# 5 - Reverso do número. Faça uma função que retorne o reverso de um número inteiro informado. 
# Por exemplo: 127 -> 721.  

def reverso_numero_matematico(numero):
    reverso = 0
    while numero > 0:
        resto = numero % 10
        reverso = (reverso * 10) + resto
        numero = numero // 10
    return reverso


print(reverso_numero_matematico(127))