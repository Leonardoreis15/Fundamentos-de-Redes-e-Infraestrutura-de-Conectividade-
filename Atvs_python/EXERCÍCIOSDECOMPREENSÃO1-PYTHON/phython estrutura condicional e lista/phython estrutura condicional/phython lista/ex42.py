# Exercício 42
print("--- Exercício 42 ---")
votos_candidato1 = 0
votos_candidato2 = 0
votos_candidato3 = 0
votos_candidato4 = 0
votos_nulos = 0
votos_em_branco = 0
total_votos = 0

print("Candidatos: 1-José, 2-João, 3-Maria, 4-Ana")
print("5-Voto Nulo, 6-Voto em Branco, 0-Encerrar votação")

while True:
    voto = int(input("Digite o código do voto: "))
    
    if voto == 0:
        break
    
    total_votos = total_votos + 1

    if voto == 1:
        votos_candidato1 = votos_candidato1 + 1
    elif voto == 2:
        votos_candidato2 = votos_candidato2 + 1
    elif voto == 3:
        votos_candidato3 = votos_candidato3 + 1
    elif voto == 4:
        votos_candidato4 = votos_candidato4 + 1
    elif voto == 5:
        votos_nulos = votos_nulos + 1
    elif voto == 6:
        votos_em_branco = votos_em_branco + 1
    else:
        print("Código de voto inválido, por favor digite novamente.")
        total_votos = total_votos - 1 # Desconsidera o voto inválido do total

print("\n--- Resultados da Eleição ---")
print(f"Total de votos para José (1): {votos_candidato1}")
print(f"Total de votos para João (2): {votos_candidato2}")
print(f"Total de votos para Maria (3): {votos_candidato3}")
print(f"Total de votos para Ana (4): {votos_candidato4}")
print(f"Total de votos Nulos (5): {votos_nulos}")
print(f"Total de votos em Branco (6): {votos_em_branco}")
print(f"Total de votos apurados: {total_votos}")

if total_votos > 0:
    percentual_nulos = (votos_nulos / total_votos) * 100
    percentual_brancos = (votos_em_branco / total_votos) * 100
    print(f"Percentagem de votos nulos sobre o total: {percentual_nulos:.2f}%")
    print(f"Percentagem de votos em branco sobre o total: {percentual_brancos:.2f}%")
else:
    print("Nenhum voto válido foi apurado.")