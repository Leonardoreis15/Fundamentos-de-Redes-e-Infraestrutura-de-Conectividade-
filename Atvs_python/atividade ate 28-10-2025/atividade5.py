with open("decrescente.txt", "w") as arquivo:
    # range(100, 0, -1) conta de 100 para trás até 1
    for i in range(100, 0, -1):
        texto_para_salvar = str(i) + "\n"
        arquivo.write(texto_para_salvar)