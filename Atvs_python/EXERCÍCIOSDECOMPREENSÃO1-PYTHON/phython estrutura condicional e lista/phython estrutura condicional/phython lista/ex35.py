# Exercício 35
print("--- Exercício 35 ---")
n_primos = int(input("Digite um número inteiro não negativo n (para a soma dos n primeiros números primos): "))

if n_primos < 0:
    print("n deve ser um número não negativo.")
else:
    soma_primos = 0
    primos_encontrados = 0
    candidato = 2 # Começa a verificar a partir do primeiro primo

    while primos_encontrados < n_primos:
        e_primo = True
        if candidato <= 1:
            e_primo = False
        else:
            for i in range(2, int(candidato**0.5) + 1):
                if candidato % i == 0:
                    e_primo = False
                    break
        
        if e_primo:
            soma_primos = soma_primos + candidato
            primos_encontrados = primos_encontrados + 1
        candidato = candidato + 1

    print(f"A soma dos {n_primos} primeiros números primos é: {soma_primos}")