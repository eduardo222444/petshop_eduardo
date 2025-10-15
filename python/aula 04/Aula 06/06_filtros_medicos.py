import numpy as np
 
arr = np.array([1,5,3,8,2,9,4,7,6]) # indicies 0= 1 , 2 = 3, 4=2 e 6=4
print(f"Array original: {arr}")
condicao = arr > 5
 
print(f"Condicao (>5): {condicao}")
print(f"valores > 5: {arr[condicao]}")
 
print(f"Condição valores entre 3 e 7: {arr[(arr >= 3) & (arr <= 7)]}")
print(f"Condição valores menores que 3 ou maiores que 7: {arr[(arr <= 3) | (arr >= 7)]}")
 
indices = [0,2,4,6]
print(f"filtro atraves de indices estaticos")
print(f"indice = {indices}: {arr[indices]}")
 
matriz=np.array([[10,20,30],
                 [40,50,60],
                 [70,80,90]])
 
print(f"Matriz original:\n{matriz}")
print(f"elementos [1,2]: {matriz[1,2]}")
print(f"elementos 1ª linha: {matriz[0,:]}")
print(f"elementos 1ª linha: {matriz[:,1]}")
 
condicao_matriz = matriz >50
print(f"codicao > 50 : \n{condicao_matriz}")
print(f"valores > 50 :\n {matriz[condicao_matriz]}")
 
dados = np.array([1,-1,2,-3,-4,5])
print(f"dados originais: {dados}")
 
print(f"positivos = {np.where(dados > 0,dados,0)}")
print(f"negativos = {np.where(dados < 0,dados,0)}")
print(f"positivos = {np.where(dados > 0)}")
 
temperatura_pessoas = np.array([36.2,37.8,26.5,38.5,36.9])
tem_febre=temperatura_pessoas>37.0
hipotermia= temperatura_pessoas < 36
print(f"febre = {temperatura_pessoas[tem_febre]}")
print(f"normal= {temperatura_pessoas[(temperatura_pessoas >= 36) & (temperatura_pessoas<=37)]}")
print(f"hipotermia= {temperatura_pessoas[hipotermia]}")
 