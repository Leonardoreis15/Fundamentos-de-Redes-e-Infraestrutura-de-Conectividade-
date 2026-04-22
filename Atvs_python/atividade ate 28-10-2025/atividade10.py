try:
    dia = int (input ("digite o dia para agendamento de 1 até 31: "))
    if dia >= 1 and dia <= 31:
        print ("agendamento concluido")
    else:
        print("Dia inválido para agendamento.")
except ValueError:
    print ("Dia inválido para agendamento.")
            
        