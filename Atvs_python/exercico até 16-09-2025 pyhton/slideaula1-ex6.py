# 6 – Um comerciante possui uma loja de artigos de R$ 1,99. 
# Para agilizar o cálculo de quanto cada cliente deve pagar ele desenvolveu uma tabela
# que contém o número de itens que o cliente comprou e ao lado o valor da conta.
# Desta forma a atendente do caixa precisa apenas contar quantos itens 
# o cliente está levando e olhar na tabela de preços. Você foi contratado para desenvolver 
# uma função que monta esta tabela de preços, que conterá os preços de 1 até 50 produtos, 
# conforme o exemplo abaixo:





def somaproduto (qntd_itens): 
    precouni = 1.99
    valortotal = qntd_itens * precouni
    return valortotal
        
          
item = float(input("quantos item o cliente está levando : "))
if item <=50 : 
    valorfinal = somaproduto(item)
    print (f" o valor final da sua compra é:  {valorfinal}")
else:
    print ("O sistema suporta até 50 itens refaça com no maximo 50 itens")





