# Exercício 43
print("--- Exercício 43 ---")
nome_ginasta = input("Digite o nome do ginasta: ")
notas = []
for i in range(7):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota)

if len(notas) < 3: # Precisa de pelo menos 3 notas para eliminar 2 e fazer média
    print("Número insuficiente de notas para o cálculo.")
else:
    melhor_nota = max(notas)
    pior_nota = min(notas)

    # Remover a melhor e a pior nota
    notas.remove(melhor_nota)
    notas.remove(pior_nota)

    # Calcular a média das notas restantes
    soma_restantes = sum(notas)
    media_final = soma_restantes / len(notas)

    print("\nResultado final:")
    print(f"Atleta: {nome_ginasta}")
    print(f"Melhor nota: {melhor_nota:.1f}")
    print(f"Pior nota: {pior_nota:.1f}")
    print(f"Média: {media_final:.2f}")