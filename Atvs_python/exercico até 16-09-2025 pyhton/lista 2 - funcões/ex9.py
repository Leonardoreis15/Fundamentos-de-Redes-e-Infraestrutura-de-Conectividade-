# 9 - Elabore uma função que receba três notas de um aluno como parâmetros e uma letra. Se a 
# letra for A, a função deverá calcular a média aritmética das notas do aluno; se for P, deverá 
# calcular a média ponderada, com pesos 5, 3 e 2. 

def calcula_media(nota1, nota2, nota3, tipo_media):
    if tipo_media == 'A':
        return (nota1 + nota2 + nota3) / 3
    elif tipo_media == 'P':
        return (nota1 * 5 + nota2 * 3 + nota3 * 2) / (5 + 3 + 2)
    else:
        return "Tipo de média inválido. Use 'A' para aritmética ou 'P' para ponderada."

# Exemplos de uso:
print(calcula_media(10, 8, 7, 'A'))
print(calcula_media(10, 8, 7, 'P'))