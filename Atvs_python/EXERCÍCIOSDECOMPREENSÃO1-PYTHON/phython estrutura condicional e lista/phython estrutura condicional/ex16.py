# Seu João precisa fazer um empréstimo automático no aplicativo, o banco aprova a transação de 
# acordo com as seguintes condições: Leia o salário de um trabalhador e o valor da prestação de 
# um empréstimo. Se a prestação for maior que 20% do salário imprima: Empréstimo não 
# concedido, caso contrário imprima: Empréstimo concedido. 

porcentagem = 0.20
salario = float(input("Qual é o seu salario ? "))
valorprestacao = float(input("Qual o valor de prestação deseja pagar? "))
condicao = salario*porcentagem 
if valorprestacao > condicao  : 
    print("Empréstimo não concedido")
else:
    print ("Empréstimo concedido")

