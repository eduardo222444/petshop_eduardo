# =============================================
# ATIVIDADE PRÁTICA - EXPLORANDO O PANDAS
# =============================================
 
# Importamos a biblioteca pandas com o apelido pd (convenção padrão)
import pandas as pd
 
# Mensagem inicial para identificar a execução
print("=== ANÁLISE DE DADOS - FUNCIONÁRIOS TECHDATA ===\n")
 
# =============================================
# CRIAÇÃO DO DATAFRAME
# =============================================
 
# Criamos um dicionário com os dados dos funcionários.
# Cada chave é o nome de uma coluna e cada lista contém os valores correspondentes.
dados = {
    'Nome': ['Ana', 'Bruno', 'Carla', 'Daniel', 'Eduardo', 'Fernanda', 'Gabriel', 'Helena'],
    'Idade': [25, 32, 29, 41, 36, 28, 45, 30],
    'Departamento': ['TI', 'RH', 'TI', 'Financeiro', 'TI', 'Marketing', 'Financeiro', 'RH'],
    'Salario': [5200, 4800, 6100, 7000, 6400, 5600, 7100, 5000],
    'Cidade': ['São Paulo', 'Rio de Janeiro', 'Curitiba', 'São Paulo', 'Belo Horizonte', 'Curitiba', 'Rio de Janeiro', 'São Paulo']
}
 
# Criamos o DataFrame a partir do dicionário
df = pd.DataFrame(dados)
 
# Exibimos o DataFrame para conferência inicial
print("DataFrame original:\n")
print(df)
 
# =============================================
# VISUALIZAÇÃO INICIAL
# =============================================
 
print("\n=== VISUALIZAÇÃO INICIAL ===")
 
# Mostra as 3 primeiras linhas
print("\nAs 3 primeiras linhas do DataFrame:")
print(df.head(3))
 
# Mostra o número de linhas e colunas (shape retorna uma tupla)
print(f"\nNúmero de linhas e colunas: {df.shape}")
 
# Mostra os nomes das colunas e tipos de dados
print("\nInformações gerais:")
df.info()
 
# =============================================
# ANÁLISE ESTATÍSTICA
# =============================================
 
print("\n=== ANÁLISE ESTATÍSTICA ===")
 
# Exibe estatísticas descritivas (média, desvio, min, max, etc.)
print("\nEstatísticas descritivas:")
print(df.describe())
 
# Calcula a média salarial da empresa
media_salarial = df['Salario'].mean()
print(f"\nMédia salarial da empresa: R$ {media_salarial:.2f}")
 
# Salário mais alto e idade mínima
salario_max = df['Salario'].max()
idade_min = df['Idade'].min()
print(f"Salário mais alto: R$ {salario_max}")
print(f"Idade mínima: {idade_min} anos")
 
# =============================================
# FILTRAGEM E SELEÇÃO DE DADOS
# =============================================
 
print("\n=== FILTRAGEM E SELEÇÃO ===")
 
# Cria um novo DataFrame apenas com os funcionários do departamento de TI
df_ti = df[df['Departamento'] == 'TI']
print("\nFuncionários do departamento de TI:")
print(df_ti)
 
# Lista nomes e salários de quem trabalha em São Paulo
df_sp = df[df['Cidade'] == 'São Paulo'][['Nome', 'Salario']]
print("\nFuncionários que trabalham em São Paulo (Nome e Salário):")
print(df_sp)
 
# Filtra funcionários com salário acima de 6000
df_salario_alto = df[df['Salario'] > 6000]
print("\nFuncionários com salário acima de R$6000:")
print(df_salario_alto)
 
# =============================================
# CRIAÇÃO DE NOVA COLUNA - FAIXA ETÁRIA
# =============================================
 
print("\n=== NOVA COLUNA: FAIXA ETÁRIA ===")
 
# Função auxiliar para classificar a idade
def faixa_etaria(idade):
    if idade < 30:
        return 'Jovem'
    elif idade < 40:
        return 'Adulto'
    else:
        return 'Sênior'
 
# Aplica a função para criar a nova coluna
df['Faixa_Etaria'] = df['Idade'].apply(faixa_etaria)
 
# Exibe o DataFrame atualizado com a nova coluna
print("\nDataFrame com nova coluna 'Faixa_Etaria':")
print(df)
 
# =============================================
# CONTAGEM E AGRUPAMENTO
# =============================================
 
print("\n=== CONTAGEM E AGRUPAMENTO ===")
 
# Mostra quantos funcionários há em cada departamento
print("\nQuantidade de funcionários por departamento:")
print(df['Departamento'].value_counts())
 
# Calcula o salário médio por departamento
print("\nSalário médio por departamento:")
print(df.groupby('Departamento')['Salario'].mean())
 
# =============================================
# DESAFIO EXTRA
# =============================================
 
print("\n=== DESAFIO EXTRA ===")
 
# Cria DataFrame com funcionários de TI que trabalham em São Paulo
df_ti_sp = df[(df['Departamento'] == 'TI') & (df['Cidade'] == 'São Paulo')][['Nome', 'Idade', 'Salario']]
 
print("\nFuncionários de TI que trabalham em São Paulo:")
print(df_ti_sp)
 
# =============================================
# FINALIZAÇÃO
# =============================================
 
print("\n✅ Análise concluída com sucesso!")
 
 