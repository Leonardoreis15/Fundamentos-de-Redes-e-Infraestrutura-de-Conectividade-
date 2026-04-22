# 17 - Crie uma função que retorne uma lista com valor padrão. Para esta função, consideraremos 
# como argumentos de entrada a quantidade de elementos e o valor padrão a ser atribuído a 
# todos eles. Exemplo de retorno:

def criar_lista_padrao(quantidade, valor_padrao):
    return [valor_padrao] * quantidade

# Exemplos de uso:
print(criar_lista_padrao(8, 1))
print(criar_lista_padrao(4, "A"))


