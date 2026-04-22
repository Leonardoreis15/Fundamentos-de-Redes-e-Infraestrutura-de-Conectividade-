nome_do_arquivo = input("Digite o nome do arquivo .txt para tentar abrir: ")

try:
    
    with open(nome_do_arquivo, "r", encoding="utf-8") as arquivo:
        print(f"Sucesso! Arquivo '{nome_do_arquivo}' encontrado e aberto.")
        

except FileNotFoundError:
    print("Arquivo não encontrado.")