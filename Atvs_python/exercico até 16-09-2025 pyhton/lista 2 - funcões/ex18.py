# 18 - Crie uma função que receba como argumento uma lista, com valores de qualquer tipo. A função 
# deve imprimir todos os elementos da lista numerando-os. Exemplo: 
# 1, Pera 
# 2, Uva 
# 3, Maça 
# 4, Salada mista

def imprimir_lista_numerada(lista):
    for i, elemento in enumerate(lista):
        print(f"{i+1}, {elemento}")

# Exemplo de uso:
minha_lista = ["Pera", "Uva", "Maça", "Salada mista"]
imprimir_lista_numerada(minha_lista)


