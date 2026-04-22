# Exercício 24
print("--- Exercício 24 ---")
soma_idades = 0
total_individuos = 0
while True:
    idade = int(input("Digite a idade (0 para terminar): "))
    if idade == 0:
        break
    if idade < 0:
        print("Idade inválida (negativa), por favor, digite uma idade válida.")
        continue # Pula para a próxima iteração
    soma_idades = soma_idades + idade
    total_individuos = total_individuos + 1

if total_individuos > 0:
    media_idades = soma_idades / total_individuos
    print(f"A idade média do grupo é: {media_idades:.2f}")
else:
    print("Nenhuma idade válida foi inserida.")