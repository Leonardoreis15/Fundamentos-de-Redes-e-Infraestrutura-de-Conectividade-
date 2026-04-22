# 11 - Crie uma função que receba como argumento uma lista, com valores de qualquer tipo.
# A função deve imprimir todos os elementos da lista numerando-os. Exemplo:
# 1, Pera
# 2, Uva
# 3, Maça
# 4, Salada mista 
 

lista_de_compras = ["Pera", "Uva", "Maçã", "Salada mista"]

def n_lista(lista_itens):
    contador = 1
    for item in lista_itens:
        print(f"{contador}, {item}")
        contador = contador + 1

n_lista(lista_de_compras)