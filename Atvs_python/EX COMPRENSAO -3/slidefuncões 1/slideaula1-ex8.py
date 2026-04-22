# Um pescador, comprou um PC para controlar o rendimento diário de seu trabalho.
# Toda vez que ele traz um peso de peixes maior que o estabelecido 
# pelo regulamento de pesca do MS (50 Kg) deve pagar uma multa de R$ 4,00 por quilo excedente.
# O pescador precisa que você crie uma função para ler a quantidade de peixes e calcular o excesso.
# Gravar na variável excesso a quantidade de quilos além do limite e na variável 
# multa o valor da multa que o pescador deverá pagar. Imprima os dados do programa com as mensagens adequadas.




def calculo_multa(peso): 
    taxa = 4
    if peso > 50 :
        pesoa_acima = peso - 50 
        valorexcedente = pesoa_acima * taxa
        return valorexcedente
    else :
        return 0


peso_informado = float(input("Qual o peso do peixe: "))


multa_final = calculo_multa(peso_informado)
if multa_final > 0:
    print(f"A multa a ser paga é de: R$ {multa_final}")
else:
    print("Não teve excedente de peso, nenhuma multa a ser paga.")
    










