# 16 – Crie uma função que receba múltiplos argumentos não nomeados, 
# considere que a função receba números flutuantes como argumentos 
# e retorne a média dos argumentos.



def calcular_media(*args):
    return sum(args) / len(args)


media_calculada = calcular_media(10, 8, 9, 7)
print(f"A média é: {media_calculada}")