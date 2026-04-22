# Dados três valores, A, B, C, verificar se eles podem ser valores dos lados de um triangulo, se 
# forem, se é um triângulo escaleno, equilátero ou isóscele, considerando os seguintes conceitos:  
# O comprimento de cada lado de um triangulo é menor do que a soma dos outros dois lados.  
# Chama-se equilátero o triângulo que tem três lados iguais.  
# Denominam-se isósceles o triângulo que tem o comprimento de dois lados iguais.    
# Recebe o nome de escaleno o triângulo que tem os três lados diferentes.  





lado_a = float(input("Digite o valor do lado A: "))
lado_b = float(input("Digite o valor do lado B: "))
lado_c = float(input("Digite o valor do lado C: "))


if (lado_a + lado_b > lado_c) and \
   (lado_a + lado_c > lado_b) and \
   (lado_b + lado_c > lado_a):
    
    print("Os valores formam um triângulo.")
    
    
    if (lado_a == lado_b) and (lado_b == lado_c):
        print("Este é um triângulo Equilátero.")
    elif (lado_a == lado_b) or (lado_a == lado_c) or (lado_b == lado_c):
        print("Este é um triângulo Isósceles.")
    else:
        print("Este é um triângulo Escaleno.")
else:
    print("Os valores não formam um triângulo.")