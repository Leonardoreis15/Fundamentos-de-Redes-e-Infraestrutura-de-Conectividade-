frases = []
print("Digite suas frases. Digite 'sair' para terminar.")

while True:
    frase = input("Nova frase: ")
    if frase.lower() == 'sair':
        break

    
    frases.append(frase + "\n")


with open("frases.txt", "w", encoding="utf-8") as arquivo:
    arquivo.writelines(frases)

print("Frases salvas em 'frases.txt'!")