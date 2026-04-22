# Leia a idade e o tempo de serviço de um trabalhador e escreva se ele pode ou não se aposentar. 
# As condições para aposentadoria são:  
# Ter pelo menos 65 anos,  
# Ou ter trabalhado pelo menos 30 anos,  
# Ou ter pelo menos 60 anos e trabalhado pelo menos 25 anos. 



idade = int(input("Digite a idade do trabalhador: "))
tempo_servico = int(input("Digite o tempo de serviço (em anos): "))

condicao1 = idade >= 65
condicao2 = tempo_servico >= 30
condicao3 = (idade >= 60) and (tempo_servico >= 25)


if condicao1 or condicao2 or condicao3:
    print("O trabalhador pode se aposentar.")
else:
    print("O trabalhador NÃO PODE se aposentar.")
