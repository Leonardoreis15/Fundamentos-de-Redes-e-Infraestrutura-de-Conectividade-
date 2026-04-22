# Crie uma função que receba dois números como parâmetros e mostre a potência do número 
# elevado a n vezes, exemplo: 

def pot(base, expoente):
    for i in range(1, expoente + 1):
        resultado = base ** i
        print(f"{base} ** {i} = {resultado}")


pot(2, 3)