idade = 25
 
if idade >= 18:
    print(f"sua idade: {idade} anos, Você é maior de idade")
else:
    print(f"sua idade: {idade} anos, Você é menor de idade")
 
nota = 8.25
 
if nota >= 9:
    conceito = "excelente"
elif nota >= 7:
    conceito = "bom"
elif nota >= 5:
    conceito = "regular"
else:
    conceito = "insuficiente"
print(f"sua nota e: {nota} e seu conceito é: {conceito}")
 
dia = 2
 
match dia:
    case 1:
        print("domingo")
    case 2:
        print("segunda")
    case 3:
        print("terça")
    case 4:
        print("quarta")
    case 5:
        print("quinta")
    case 6:
        print("sexta")
    case 7:
        print("sábado")for i in range(6):

    print(f"numero {i}")
