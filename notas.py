import pandas as pd
from pesos_ligas import pesos

url = "estatisticas_comp_extraidas_do_fm27.csv"

dados = pd.read_csv(url, sep=';')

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

    #calculo da % dos cabeceios certos
    porcentagem_cabeceios_certos = (df['Cabs'] / df['Cab A']) * 100
    df['% Cabeceios Certos'] = round(porcentagem_cabeceios_certos, 2)

    #calculo da % dos desarmes certos
    porcentagem_desarmes_certos = (df['Des C'] / df['T Desa']) * 100
    df['% Desarmes Certos'] = round(porcentagem_desarmes_certos, 2)
    
    #calculo das interceptações por /90
    interceptacoes_por_90 = df['Crt'] / df['Minutos'] * 90
    df['Interceptações /90'] = round(interceptacoes_por_90, 2)
   
    #calculo da % dos passes certos
    porcentagem_passes_certos = (df['Ps C'] / df['Pas A']) * 100
    df['% Passes Certos'] = round(porcentagem_passes_certos, 2)
    
    #calculo da % dos passes em progressão
    porcentagem_passes_progressao = (df['PeP'] / df['Pas A']) * 100
    df['% Passes Em Progressão'] = round(porcentagem_passes_progressao, 2)
    
    #calculo da nota do número de faltas comedidas por /90
    faltas_90 = df['Faltas'] / df['Minutos'] * 90
    df['Faltas /90'] = faltas_90.round(2)

    #calculos das notas finais
    df['Nota Cabeceios Certos'] = normalizar_notas_estatistica_positiva(porcentagem_cabeceios_certos)
    df['Nota Desarmes Certos'] = normalizar_notas_estatistica_positiva(porcentagem_desarmes_certos)
    df['Nota Interceptações /90'] = normalizar_notas_estatistica_positiva(interceptacoes_por_90)
    df['Nota Passes Certos'] = normalizar_notas_estatistica_positiva(porcentagem_passes_certos)
    df['Nota Passes Em Progressão'] = normalizar_notas_estatistica_positiva(porcentagem_passes_progressao)
    df['Nota Faltas /90'] = normalizar_notas_estatistica_negativa(faltas_90)

    return df

#função para calcular a nota final, utilizando um dicionario para atribuir o peso para cada nota de estatistica
def calcular_nota_final(df, pesos):
    nota_final = 0
    for coluna_nota, peso in pesos.items():
        nota_final += df[coluna_nota] * peso
    return nota_final

#função para criar um data frame reduzido, apenas com as informações necessarias
def formatar_df_zagueiros(dados):
    df = dados.copy()
    colunas_iniciais = df.loc[:, 'Jogador': 'Salário'] #colunas inicias com as informações do jogador
    colunas_finais = df.loc[:, 'Jogos Completos': 'Nota Final'] #colunas finais com as notas das estatisticas
    df_unido = pd.concat([colunas_iniciais, colunas_finais], axis=1) #união das colunas escolhidas
    df_unido = df.sort_values(by="Nota Final", ascending=False).reset_index(drop=True) #ordenação em ordem decrescente do data frame com base na coluna nota final
    return df_unido