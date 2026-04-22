# 15 – Crie uma função que receba múltiplos argumentos não nomeados, 
# considere que a função receba números inteiros como argumentos e 
# retorne a soma dos argumentos.



def somar_tudo(*args):
    return sum(args)


resultado = somar_tudo(10, 20, 30, 40)
print(f"A soma é: {resultado}")