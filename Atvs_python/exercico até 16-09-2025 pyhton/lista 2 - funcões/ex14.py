# 14 - Elabore uma função que receba por parâmetro dois valores X e Z. Calcule e retorne o resultado 
# de XZ para o programa principal. Atenção não utilize nenhuma função pronta de 
# exponenciação.  


def potencia(base, expoente):
    resultado = 1
    for _ in range(expoente):
        resultado *= base
    return resultado

# Exemplo de uso:
print(potencia(2, 3))