## Crie um programa que receba a altura e o sexo de uma pessoa e calcule e mostre seu peso ideal, 
## utilizando as seguintes formulas (onde h corresponde à altura):  
## • Homens: (72.7∗ h)−58  
## • Mulheres: (62,1∗ h)−44,7 

h = float (input("Qual a sua altura "))
sexo = input("Qual o sua sexo ? M - Masculino ou F - Feminino:")

if sexo == "M" or sexo == "m":
    pesoidealhomem = (72.7 * h) - 58
    print (f"O seu peso ideal é :: {pesoidealhomem} kg")

elif sexo == "F" or sexo == "f":
    pesoidealmulher = (62.1 * h) - 44.7 
    print (f"O seu peso ideal é : {pesoidealmulher} kg")
    
    