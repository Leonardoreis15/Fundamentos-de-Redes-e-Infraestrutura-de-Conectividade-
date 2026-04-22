##### Faça um Programa que pergunte em que turno você estuda. Peça para digitar M - Matutino ou 
### V- Vespertino ou N - Noturno. Imprima a mensagem "Bom Dia!", "Boa Tarde!" ou "Boa Noite!" 
### ou "Valor Inválido!", conforme o caso. 

Turno = str (input("Qual turno você estuda? Digite M -  Matutino, V - Vespertino  ou N - Noturno: \n"))

if Turno == str ("M"):
    print(" Bom dia! ")
elif Turno == str ("V"):
    print ("Boa Tarde!")
elif Turno == str ("N"):
    print ("Boa noite!")
else:
    print("Valor Inválido")    
