 
# Solicita a idade do usuário
idade = int(input("Digite sua idade: "))
 
# Verifica a faixa etária e exibe a mensagem correspondente
if 0 <= idade <= 12:
    print("Você é uma Criança.")
    print("Bem-vindo, pequeno explorador!")
elif 13 <= idade <= 17:
    print("você é um Adolescente.")
    print("E aí, jovem! Aproveite essa fase cheia de descobertas!")
elif 18 <= idade <= 59:
    print("Você e um Adulto.")
    print("Bem-vindo, adulto responsável!")
elif idade >= 60:
    print("Você e um Idoso.")
    print("Bem-vindo, sábio e experiente!")
else:
    print("Idade inválida. Por favor, digite um número positivo.")
 
import time  # Importa o módulo time para usar o sleep
 
# Contagem progressiva de 1 até 10
print("contagem progressiva:")
for i in range(1, 11):
    print(i)
    time.sleep(0.5)
 
print()  # Linha em branco para separar as contagens
 
print("contagem regressiva:")
for i in range(10, 0, -1):
    print(i)
    time.sleep(0.5)
 
print(" Fim da contagem!")
 
#contagem de 0 ate 5
 
for i in range(6):
    print(f"numero {i}")
   
    for i in range(1,6):
        print(f"numero {i}")
       
#contagem regressiva
for i in range(10,0,-1):
    print(f"numero {i}")
   
print(f"contagem 10 ate 1 pulandso de 2 em 2")
for i in range(10,0,-2):
    print(f"numero {i}")
   
frutas =["maça", "pera", "banana", "uva"]
print(f"contagem a partir de uma lista")
print(frutas)
 
for f in frutas:
    print(f"-{f}")
   
for i, f in enumerate(frutas):
    print(f"indice={i+i}-{f}")
   
idade=[30,15,12,18,25,64,17,22,23,40,50]
maiores_de_18=0
menores_de_18=0
 
for i in idade:
    if i >= 18:
        maiores_de_18 = maiores_de_18 + 1
    else:
        menores_de_18 +=1
print(f"Quantidade de numeros maiores de 18: {maiores_de_18}")
print(f"Quantidade de numeros menores de 18: {menores_de_18}")
 
print("tabuada do 7")
for i in range(1,11):
    resultado = 7 * i
    print(f"7 * {i} = {resultado}")
 