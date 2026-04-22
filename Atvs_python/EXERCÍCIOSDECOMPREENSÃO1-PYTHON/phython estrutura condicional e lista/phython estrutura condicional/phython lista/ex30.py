# Exercício 30
print("--- Exercício 30 ---")
vetor = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
valor_usuario = int(input("Digite um valor para verificar no vetor: "))

encontrado = False
for elemento in vetor:
    if elemento == valor_usuario:
        encontrado = True
        break

if encontrado:
    print(f"O valor {valor_usuario} foi encontrado no vetor.")
else:
    print(f"O valor {valor_usuario} não foi encontrado no vetor.")