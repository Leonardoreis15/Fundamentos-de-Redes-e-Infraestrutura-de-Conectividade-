# 2 - desafio 


def controlar_semaforo():
    print("Digite o status para cada cor (1 para ligado, 0 para desligado):")
    vermelho = int(input("Vermelho: "))
    amarelo = int(input("Amarelo: "))
    verde = int(input("Verde: "))

    total_ligado = vermelho + amarelo + verde
    status_binario = f"{vermelho}{amarelo}{verde}"

    if total_ligado == 0:
        print("Semáforo desligado!")
        print(f"Status: {status_binario}")
    elif total_ligado > 1:
        print("Entrada inválida!")
    elif total_ligado == 1:
        if vermelho == 1:
            print("Vermelho ON!")
            print(f"Status: {status_binario}")
        elif amarelo == 1:
            print("Amarelo ON!")
            print(f"Status: {status_binario}")
        elif verde == 1:
            print("Verde ON!")
            print(f"Status: {status_binario}")


controlar_semaforo()