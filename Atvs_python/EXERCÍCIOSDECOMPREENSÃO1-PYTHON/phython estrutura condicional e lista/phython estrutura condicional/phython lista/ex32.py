# Exercício 32
print("--- Exercício 32 ---")
vetor_caracteres = []
for i in range(10):
    char = input(f"Digite o {i+1}º caractere: ").lower()
    vetor_caracteres.append(char)

consoantes_contadas = 0
lista_consoantes = []
vogais = "aeiou"

for char in vetor_caracteres:
    if 'a' <= char <= 'z' and char not in vogais:
        consoantes_contadas = consoantes_contadas + 1
        lista_consoantes.append(char)

print("Número de consoantes lidas:", consoantes_contadas)
print("Consoantes:", lista_consoantes)