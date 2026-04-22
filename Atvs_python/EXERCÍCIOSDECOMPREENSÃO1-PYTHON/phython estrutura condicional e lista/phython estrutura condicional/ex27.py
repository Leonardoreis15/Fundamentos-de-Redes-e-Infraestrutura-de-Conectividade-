
# Determine se um determinado ano lido é bissexto. Sendo que um ano e bissexto se for divisível 
# por 400 ou se for divisível por 4 e não for divisível por 100. Por exemplo: 1988, 1992, 1996  




ano = int(input("Digite um ano para verificar se é bissexto: "))
if (ano % 400 == 0) or ((ano % 4 == 0) and (ano % 100 != 0)):
    print(f"O ano {ano} É bissexto.")
else:
    print(f"O ano {ano} NÃO é bissexto.")