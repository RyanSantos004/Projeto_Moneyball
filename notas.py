import pandas as pd
from pesos_ligas import pesos

url = "estatisticas_comp_extraidas_do_fm27.csv"

dados = pd.read_csv(url, sep=';')

#retorna o número de jogos completos (não necessariamente o jogador fez todos os 90min desses jogos, é um calculo baseado no numero de minutos jogados)
dados['Jogos Completos'] = round(dados['Minutos']/90, 0)
#recebe o peso da liga, para o calculo da nota final (ligas mais fracas, tem um peso menor e vice-versa)
dados['Peso da Liga'] = dados['Divisão'].map(pesos).fillna(0.75) # Valor padrão caso apareça alguma liga fora da lista

#função para normalizar estatisticas onde quanto maior o número, melhor.
def normalizar_notas_estatistica_positiva(estatistica_escolhida):
    minimo = estatistica_escolhida.min()
    maximo = estatistica_escolhida.max()

    if maximo == minimo:
        return 0.0
    return round(((estatistica_escolhida - minimo) / (maximo - minimo)) * 10, 2)

#função para normalizar estatisticas onde quanto menor o número, melhor.
def normalizar_notas_estatistica_negativa(estatistica_escolhida):
    minimo = estatistica_escolhida.min()
    maximo = estatistica_escolhida.max()

    if maximo == minimo:
        return 0.0
    return round(((maximo - estatistica_escolhida) / (maximo - minimo)) * 10, 2)

#função para calcular notas de zagueiros
def calcular_notas_zagueiros(dados):
    df = dados.copy()

    #calculo da nota da porcentagem dos cabeceios certos
    df['% Cabeceios Certos'] = round((df['Cabs'] / df['Cab A']) * 100, 2)
    df['Nota Cabeceios Certos'] = normalizar_notas_estatistica_positiva(df['% Cabeceios Certos'])

    #calculo da nota da porcentagem dos desarmes certos
    df['% Desarmes Certos'] = round((df['Des C'] / df['T Desa']) * 100, 2)
    df['Nota Desarmes Certos'] = normalizar_notas_estatistica_positiva(df['% Desarmes Certos'])

    #calculo da nota das interceptações por /90
    df['Interceptações /90'] = round(df['Crt'] / df['Minutos'] * 90, 2)
    df['Nota Interceptações /90'] = normalizar_notas_estatistica_positiva(df['Interceptações /90'])

    #calculo da nota da porcentagem dos passes certos
    df['% Passes Certos'] = round((df['Ps C'] / df['Pas A']) * 100, 2)
    df['Nota Passes Certos'] = normalizar_notas_estatistica_positiva(df['% Passes Certos'])

    #calculo da nota da porcentagem dos passes em progressão
    df['% Passes Em Progressão'] = round((df['PeP'] / df['Pas A']) * 100, 2)
    df['Nota Passes Em Progressão'] = normalizar_notas_estatistica_positiva(df['% Passes Em Progressão'])

    #calculo da nota do número de faltas comedidas por /90
    faltas_90 = df['Faltas'] / df['Minutos'] * 90
    df['Faltas /90'] = faltas_90.round(2)
    df['Nota Faltas /90'] = normalizar_notas_estatistica_negativa(faltas_90)

    return df

#função para calcular a nota final, utilizando um dicionario para atribuir o peso para cada nota de estatistica
def calcular_nota_final(df, pesos):
    nota_final = 0
    for coluna_nota, peso in pesos.items():
        nota_final += df[coluna_nota] * peso
    return nota_final