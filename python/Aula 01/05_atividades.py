# nivel 1
# 1. Soma de dois números inteiros

a = int(input("Digite o primeiro número inteiro: "))

b = int(input("Digite o segundo número inteiro: "))

print(f"Soma: {a + b}")
 
# 2. Concatenar strings

nome = input("Digite seu nome: ")

sobrenome = input("Digite seu sobrenome: ")

print(f"Nome completo: {nome} {sobrenome}")
 
# 3. Área de um quadrado

lado = float(input("Digite o valor do lado do quadrado: "))

print(f"Área do quadrado: {lado * lado}")
 


# 3. Área de um quadrado

lado = float(input("Digite o valor do lado do quadrado: "))

print(f"Área do quadrado: {lado * lado}")

#🟡 Nível Médio (4 a 7)


# 4. Média de três números

n1 = float(input("Digite o primeiro número: "))

n2 = float(input("Digite o segundo número: "))

n3 = float(input("Digite o terceiro número: "))

media = (n1 + n2 + n3) / 3

print(f"Média: {media:.2f}")
 
# 5. Conversão Celsius → Fahrenheit

celsius = float(input("Digite a temperatura em Celsius: "))

fahrenheit = (celsius * 9/5) + 32

print(f"Temperatura em Fahrenheit: {fahrenheit:.2f}")
 
# 6. Cálculo de idade (considerando ano fixo 2025)

ano_nascimento = int(input("Digite seu ano de nascimento: "))

idade = 2025 - ano_nascimento

print(f"Sua idade em 2025 será: {idade} anos")
 
# 7. Calculadora simples

x = float(input("Digite o primeiro número: "))

y = float(input("Digite o segundo número: "))

operacao = input("Escolha a operação (+, -, *, /): ")
 
if operacao == '+':
    print(f"Resultado: {x + y}")
elif operacao == '-':
    print(f"Resultado: {x - y}")
elif operacao == '*':
    print(f"Resultado: {x * y}")
elif operacao == '/':
    if y != 0:
        print(f"Resultado: {x / y}")
    else:
        print("Erro: Divisão por zero!")
else:
    print("Operação inválida.")
 
 
# 8. Divisão inteira e resto
num1 = int(input("Digite o primeiro número inteiro: "))
num2 = int(input("Digite o segundo número inteiro: "))
print(f"Divisão inteira: {num1 // num2}")
print(f"Resto da divisão: {num1 % num2}")

# 9. Cálculo de IMC

peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros: "))
imc = peso / (altura ** 2)
print(f"Seu IMC é: {imc:.2f}")
if imc < 18.5:
    print("Classificação: Abaixo do peso")
elif imc < 25:
    print("Classificação: Normal")
elif imc < 30:
    print("Classificação: Sobrepeso")
else:
    print("Classificação: Obesidade")
 
# 10. Potência e raiz

import math
numero = float(input("Digite um número: "))
print(f"Quadrado: {numero ** 2}")
print(f"Cubo: {numero ** 3}")

print(f"Raiz quadrada: {math.sqrt(numero):.2f}")
 
