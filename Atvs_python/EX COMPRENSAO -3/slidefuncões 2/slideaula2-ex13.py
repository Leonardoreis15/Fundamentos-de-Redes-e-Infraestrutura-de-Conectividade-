# 13 – Crie uma função que retorne uma lista com valor padrão.
# Para esta função, consideraremos como argumentos de entrada
# a quantidade de elementos e o valor padrão a ser atribuído a todos eles. 
# Exemplo de retorno:
# [1,1,1,1,1,1,1,1]
# [“A”,”A”,”A”,”A”]



def lista_padrao(qntd, valor_padrao):
    lista_final = []
    for _ in range(qntd):
        lista_final.append(valor_padrao)
    return lista_final


lista_1 = lista_padrao(8, 1)
print(lista_1)

lista_2 = lista_padrao(4, "A")
print(lista_2)