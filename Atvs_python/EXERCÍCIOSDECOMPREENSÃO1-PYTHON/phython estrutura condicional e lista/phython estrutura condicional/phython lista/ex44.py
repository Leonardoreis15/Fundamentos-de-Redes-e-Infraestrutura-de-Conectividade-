# Exercício 44
print("--- Exercício 44 ---")
import math

idade_mais_velha = 0
altura_mais_alta = 0.0
maior_peso = 0.0
soma_alturas = 0.0
soma_imc = 0.0
count_masculino = 0
count_feminino = 0
total_pessoas = 25

for i in range(total_pessoas):
    print(f"\nDados da pessoa {i+1}:")
    idade = int(input("Idade: "))
    sexo = input("Sexo (M/F): ").upper()
    altura = float(input("Altura (m): "))
    peso = float(input("Peso (kg): "))

    if idade > idade_mais_velha:
        idade_mais_velha = idade
    
    if altura > altura_mais_alta:
        altura_mais_alta = altura
    
    if peso > maior_peso:
        maior_peso = peso
    
    soma_alturas = soma_alturas + altura
    
    if altura > 0: # Evitar divisão por zero para IMC
        imc = peso / (altura ** 2)
        soma_imc = soma_imc + imc
    
    if sexo == 'M':
        count_masculino = count_masculino + 1
    elif sexo == 'F':
        count_feminino = count_feminino + 1

print("\n--- Resultados da Academia ---")
print(f"Idade da pessoa mais velha: {idade_mais_velha} anos")
print(f"Altura da pessoa mais alta: {altura_mais_alta:.2f} m")
print(f"Maior peso: {maior_peso:.2f} kg")

if total_pessoas > 0:
    media_altura = soma_alturas / total_pessoas
    print(f"Média de altura: {media_altura:.2f} m")
    
    media_imc = soma_imc / total_pessoas
    print(f"Média de IMC: {media_imc:.2f}")

    percentual_masculino = (count_masculino / total_pessoas) * 100
    percentual_feminino = (count_feminino / total_pessoas) * 100
    print(f"Percentagem de Sexo Masculino: {percentual_masculino:.2f}%")
    print(f"Percentagem de Sexo Feminino: {percentual_feminino:.2f}%")
else:
    print("Nenhum dado de pessoa foi inserido.")