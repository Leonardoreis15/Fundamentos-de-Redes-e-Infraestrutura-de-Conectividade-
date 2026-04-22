# 10 -Elabore uma função que receba dois valores numéricos e um símbolo. Este símbolo 
# representara a operação que se deseja efetuar com os números. Se o símbolo for + deverá ser 
# realizada uma adição, se for − uma subtração, se for / uma divisão e se for ∗ será efetuada uma 
# multiplicação. 



def calculadora(valor1, valor2, simbolo):
    if simbolo == '+':
        return valor1 + valor2
    elif simbolo == '-':
        return valor1 - valor2
    elif simbolo == '/':
        if valor2 != 0:
            return valor1 / valor2
        else:
            return "Erro: Divisão por zero."
    elif simbolo == '*':
        return valor1 * valor2
    else:
        return "Símbolo de operação inválido."

# Exemplos de uso:
print(calculadora(10, 5, '+'))
print(calculadora(10, 5, '/'))
print(calculadora(10, 0, '/'))