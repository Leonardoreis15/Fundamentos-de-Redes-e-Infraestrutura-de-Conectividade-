peso = float(input("Digite seu peso (kg): "))
altura = float(input("Digite sua altura (m): "))

if peso <= 0 or altura <= 0:
    print("Peso e altura devem ser valores positivos.")
else:
    imc = peso / (altura ** 2)
    classificacao = ""

    if imc < 18.5:
        classificacao = "Abaixo do Peso"
    elif imc <= 24.9:
        classificacao = "Saudável"
    elif imc <= 29.9:
        classificacao = "Peso em excesso"
    elif imc <= 34.9:
        classificacao = "Obesidade Grau I"
    elif imc <= 39.9:
        classificacao = "Obesidade Grau II (severa)"
    else:
        classificacao = "Obesidade Grau III (mórbida)"

    print(f"Seu IMC é: {imc:.2f}")
    print(f"Classificação: {classificacao}")