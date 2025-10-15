# 🧩 Atividades de Python – Estruturas de Controle e Laços
# =======================================================
# Nível Fácil, Médio e Difícil
# Autor: Gerado com auxílio do ChatGPT

import time

# ------------------------------
# 🟢 NÍVEL FÁCIL
# ------------------------------

# Atividade 1 – Classificação de Idade
print("=== Atividade 1 – Classificação de Idade ===")
idade = int(input("Digite sua idade: "))

if 0 <= idade <= 12:
    print("Você é uma Criança. 👶 Bem-vindo ao mundo mágico da infância!")
elif 13 <= idade <= 17:
    print("Você é um Adolescente. 🧒 Aproveite seus sonhos e aventuras!")
elif 18 <= idade <= 59:
    print("Você é um Adulto. 👨‍💼 Que sua jornada seja de sucesso e sabedoria!")
elif idade >= 60:
    print("Você é um Idoso. 👴 Que bom tê-lo aqui com toda sua experiência!")
else:
    print("Idade inválida.")

# Atividade 2 – Contagem Progressiva
print("\n=== Atividade 2 – Contagem Progressiva ===")

# Contagem progressiva
print("Contagem progressiva:")
for i in range(1, 11):
    print(i)
    time.sleep(0.5)

# Desafio extra: Contagem regressiva
print("\nContagem regressiva:")
for i in range(10, 0, -1):
    print(i)
    time.sleep(0.5)

print("🚀 Fim da contagem!")

# ------------------------------
# 🟡 NÍVEL MÉDIO
# ------------------------------

# Atividade 3 – Processador de Pacientes
print("\n=== Atividade 3 – Processador de Pacientes ===")

pacientes = []

for i in range(5):
    nome = input(f"Digite o nome do {i+1}º paciente: ")
    idade = int(input(f"Digite a idade de {nome}: "))
    pacientes.append({"nome": nome, "idade": idade})

# Calculando a média de idades
idades = [p["idade"] for p in pacientes]
media = sum(idades) / len(idades)

# Encontrando mais novo e mais velho
mais_novo = min(pacientes, key=lambda x: x["idade"])
mais_velho = max(pacientes, key=lambda x: x["idade"])

print(f"\n📊 Média de idades: {media:.1f} anos")
print(f"👶 Paciente mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
print(f"🧓 Paciente mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)")

# Atividade 4 – Menu Interativo de Cadastro
print("\n=== Atividade 4 – Menu Interativo de Cadastro ===")

nomes = []

while True:
    print("\n📋 Menu:")
    print("1 - Cadastrar nome")
    print("2 - Listar nomes cadastrados")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome a cadastrar: ")
        if nome in nomes:
            print("⚠️ Este nome já foi cadastrado!")
        else:
            nomes.append(nome)
            print(f"✅ Nome '{nome}' cadastrado com sucesso!")
    elif opcao == "2":
        if nomes:
            print("👥 Nomes cadastrados:")
            for n in nomes:
                print(f" - {n}")
        else:
            print("Nenhum nome cadastrado ainda.")
    elif opcao == "3":
        print("👋 Saindo do programa. Até logo!")
        break
    else:
        print("❌ Opção inválida, tente novamente.")
        continue

# ------------------------------
# 🔴 NÍVEL DIFÍCIL
# ------------------------------

# Atividade 5 – Validador de Agendamentos
print("\n=== Atividade 5 – Validador de Agendamentos ===")

horarios = []

print("🕒 Cadastro de horários (digite 'sair' para finalizar)")

while True:
    horario = input("Digite um horário (HH:MM): ")
    if horario.lower() == "sair":
        break
    horarios.append(horario)

conflitos = set()

# Verificação de conflitos
for i in range(len(horarios)):
    for j in range(i + 1, len(horarios)):
        if horarios[i] == horarios[j]:
            conflitos.add(horarios[i])

print("\n📅 Horários válidos:")
for horario in set(horarios):
    print(f" - {horario}")

if conflitos:
    print("\n⚠️ Conflitos encontrados:")
    for h in conflitos:
        print(f"⚠️ Conflito encontrado: horário {h} duplicado")
else:
    print("\n✅ Nenhum conflito encontrado nos agendamentos.")