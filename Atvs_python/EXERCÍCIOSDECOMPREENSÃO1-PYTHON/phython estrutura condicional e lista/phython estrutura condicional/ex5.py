##Faça um Programa que verifique se uma letra digitada é "F" ou "M". 
# Conforme a letra escreva: F - Feminino, M – Masculino ou Sexo Inválido. 
letra = str (input(" escreva uma letra M ou F: "))
if letra == str ("F"): 
    print("F - Feminino")
elif letra == str ("M"): 
    print("M - Masculino")
else : 
    print("Sexo Inválido")