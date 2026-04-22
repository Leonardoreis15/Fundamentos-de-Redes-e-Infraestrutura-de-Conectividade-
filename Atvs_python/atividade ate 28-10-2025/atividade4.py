with open("crescente.txt", "w") as arquivo:
    for i in range(1, 101):
        texto_para_salvar = str(i) + ";"
        arquivo.write(texto_para_salvar)