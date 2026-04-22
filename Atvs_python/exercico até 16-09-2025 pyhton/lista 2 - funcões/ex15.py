# 15. Crie uma função que receba uma lista como argumento, os valores da lista devem ser 
# numéricos, por fim retorne a média desses valores. 


def media_lista(lista_numerica):
    if not lista_numerica:
        return 0
    return sum(lista_numerica) / len(lista_numerica)

# Exemplo de uso:
minha_lista = [10, 20, 30, 40]
print(media_lista(minha_lista))