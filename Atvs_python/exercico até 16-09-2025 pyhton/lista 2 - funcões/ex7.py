# 7 - Crie uma função que receba uma temperatura em graus Celsius e retorne-a convertida em 
# graus Fahrenheit. A fórmula de conversão é: F = C ∗ (9.0/5.0) + 32.0, sendo F a temperatura 
# em Fahrenheit e C a temperatura em Celsius. 


def celsius_para_fahrenheit(celsius):
    return celsius * (9.0/5.0) + 32.0


print(celsius_para_fahrenheit(25))