# 5 – Escreva um programa com uma função chamada somaImposto.
# A função possui dois parâmetros formais: 
# taxaImposto, que é a quantia de imposto sobre vendas expressa em porcentagem e custo, 
# que é o custo de um item antes do imposto. A função “altera” 
# o valor de custo para incluir o imposto sobre vendas. 
# Por fim deve retornar o novo valor para o usuário considerando o percentual do imposto.




def somaImposto(taxaImposto,custo): 
    valor_decimal = taxaImposto / 100
    valor_imposto = custo * valor_decimal
    custofinal = custo + valor_imposto
    return custofinal


custo_produto = float(input("Digite o custo do produto: "))
taxa_percentual = float(input("Digite a taxa de imposto do produto: "))

valorfinal = somaImposto(taxa_percentual , custo_produto)

print (f" o valor final do produto com imposto é: {valorfinal}")





