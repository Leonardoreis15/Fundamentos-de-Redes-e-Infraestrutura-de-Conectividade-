# 3 – Crie uma função que imprima a quantidade de dígitos de um determinado número inteiro informado.


def contdigito(num_inteiro): 
    viratexto = str(num_inteiro)
    quantidade_de_digitos = len(viratexto)
    return quantidade_de_digitos


num_digitado = int(input("Digite um número inteiro: "))

total_digitado = contdigito(num_digitado)

print(f"O número {num_digitado} tem {total_digitado} dígitos.") 