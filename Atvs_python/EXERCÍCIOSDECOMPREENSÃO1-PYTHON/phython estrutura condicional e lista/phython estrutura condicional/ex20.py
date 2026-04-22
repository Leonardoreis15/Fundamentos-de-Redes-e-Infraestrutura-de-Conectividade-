# Escreva um programa que leia um inteiro entre 1 e 7 e imprima o dia da semana correspondente 
# a este número. Isto é, domingo equivale a 1, segunda-feira se 2, e assim por diante.  



cont = int(input("Digite um numero entre 1 e 7 \n"))
if cont == 1 :
    print("Domingo")
else :
    if cont == 2:
        print("Segunda-feira")
    else :
        if cont == 3 :
            print("Terça-feira")
        else :
            if cont == 4 :
                print("Quarta-feira")
            else :
                if cont == 5 :
                    print("Quinta-feira")
                else :
                    if cont == 6 :
                        print("Sexta-feira")
                    else :
                        if cont == 7:
                            print("Sabádo")