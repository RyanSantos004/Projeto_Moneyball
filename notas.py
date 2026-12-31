import pandas as pd
from pesos_ligas import pesos
import numpy as np
from pesos_notas_posicoes import PESOS_POR_POSICAO

#função para normalizar estatisticas onde quanto maior o número, melhor.
def _normalizar_notas_estatistica_positiva(estatistica_escolhida):
    minimo = estatistica_escolhida.min()
    maximo = estatistica_escolhida.max()

    if maximo == minimo:
        return 0.0
    return round(((estatistica_escolhida - minimo) / (maximo - minimo)) * 10, 2)

#função para normalizar estatisticas onde quanto menor o número, melhor.
def _normalizar_notas_estatistica_negativa(estatistica_escolhida):
    minimo = estatistica_escolhida.min()
    maximo = estatistica_escolhida.max()

    if maximo == minimo:
        return 0.0
    return round(((maximo - estatistica_escolhida) / (maximo - minimo)) * 10, 2)

#função para garatir que não haverá erros por divisoes por 0
def _divisao_segura(numerador: pd.Series, denominador: pd.Series, fator: float = 1) -> pd.Series:
    return (numerador / denominador.replace(0, np.nan)).fillna(0) * fator #se o valor for 0, é alterado para 'nan' (garantindo que não haverá erros), e depois retorna para 0 (celulas vazias também são transformadas em 0)

#função para calcular notas de goleiros
def calcular_notas_goleiros(dados: pd.DataFrame) -> pd.DataFrame:
    if dados.empty:
        return dados.copy() #se o dataframe for vazio, ele mesmo é retornado para que contas desnecessárias não sejam feitas
    df = dados.copy()

    fator_multiplicador_porcentagem = 100

    #calculo da % de defesas realizadas
    porcentagem_defesas_realizadas = df['% Df']
    df['% Defesas Realizadas'] = porcentagem_defesas_realizadas.round(2)

    #calculo da % dos passes certos
    porcentagem_passes_certos = _divisao_segura(df['Ps C'], df['Pas A'], fator_multiplicador_porcentagem)
    df['% Passes Certos'] = porcentagem_passes_certos.round(2)

    #calculo da % de pênaltis defendidos
    porcentagem_penaltis_defendidos = _divisao_segura(df['Pen. Defendidos'], df['Pen. Enfrentados'], fator_multiplicador_porcentagem)
    df['% Pênaltis Defendidos'] = porcentagem_penaltis_defendidos.round(2)

    #calculos das notas finais
    df['Nota xG Evitados'] = _normalizar_notas_estatistica_positiva(df['xGD'])
    df['Nota Defesas Realizadas'] = _normalizar_notas_estatistica_positiva(porcentagem_defesas_realizadas)
    df['Nota Passes Certos'] = _normalizar_notas_estatistica_positiva(porcentagem_passes_certos)
    df['Nota Erros Geraram Gol'] = _normalizar_notas_estatistica_negativa(df['EPG'])
    df['Nota Pênaltis Defendidos'] = _normalizar_notas_estatistica_positiva(porcentagem_penaltis_defendidos)

    return df


#função para calcular notas de zagueiros
def calcular_notas_zagueiros(dados: pd.DataFrame) -> pd.DataFrame:
    if dados.empty:
        return dados.copy() #se o dataframe for vazio, ele mesmo é retornado para que contas desnecessárias não sejam feitas
    df = dados.copy()

    fator_multiplicador_porcentagem = 100
    fator_multiplicador_por_90 = 90
    #calculo da % dos cabeceios certos
    porcentagem_cabeceios_certos = _divisao_segura(df['Cabs'], df['Cab A'], fator_multiplicador_porcentagem)
    df['% Cabeceios Certos'] = round(porcentagem_cabeceios_certos, 2)

    #calculo da % dos desarmes certos
    porcentagem_desarmes_certos = _divisao_segura(df['Des C'], df['T Desa'], fator_multiplicador_porcentagem)
    df['% Desarmes Certos'] = round(porcentagem_desarmes_certos, 2)
    
    #calculo das interceptações por /90
    interceptacoes_por_90 = _divisao_segura(df['Crt'], df['Minutos'], fator_multiplicador_por_90)
    df['Interceptações /90'] = round(interceptacoes_por_90, 2)
   
    #calculo da % dos passes certos
    porcentagem_passes_certos = _divisao_segura(df['Ps C'], df['Pas A'], fator_multiplicador_porcentagem)
    df['% Passes Certos'] = round(porcentagem_passes_certos, 2)
    
    #calculo da % dos passes em progressão
    porcentagem_passes_progressao = _divisao_segura(df['PeP'], df['Pas A'], fator_multiplicador_porcentagem)
    df['% Passes Em Progressão'] = round(porcentagem_passes_progressao, 2)
    
    #calculo da nota do número de faltas cometidas por /90
    faltas_90 = _divisao_segura(df['Faltas'], df['Minutos'], fator_multiplicador_por_90)
    df['Faltas /90'] = round(faltas_90, 2)

    #calculos das notas finais
    df['Nota Cabeceios Certos'] = _normalizar_notas_estatistica_positiva(porcentagem_cabeceios_certos)
    df['Nota Desarmes Certos'] = _normalizar_notas_estatistica_positiva(porcentagem_desarmes_certos)
    df['Nota Interceptações /90'] = _normalizar_notas_estatistica_positiva(interceptacoes_por_90)
    df['Nota Passes Certos'] = _normalizar_notas_estatistica_positiva(porcentagem_passes_certos)
    df['Nota Passes Em Progressão'] = _normalizar_notas_estatistica_positiva(porcentagem_passes_progressao)
    df['Nota Faltas /90'] = _normalizar_notas_estatistica_negativa(faltas_90)

    return df

#dicionario para indicar a posicao que se conecta com a funcao de calcular a nota da posicao
_FUNCOES_CALCULO = {
    'zagueiro': calcular_notas_zagueiros,
    'goleiro': calcular_notas_goleiros,
}

#função que identifica a posicao para a realizacao dos calculos correspondentes a ela
def identificar_posicao(dados: pd.DataFrame, posicao: str) -> pd.DataFrame:
    posicao_chave = posicao.lower().strip() #mantem o texto em minusculo para evitar erros de escrita e remove espacos em branco no fim ou inicio do texto

    #verifica se a posicao existe nos dois dicionarios
    if posicao_chave not in _FUNCOES_CALCULO or posicao_chave not in PESOS_POR_POSICAO:
        raise ValueError(f"Posição inválida ou não configurada nos dicionarios: '{posicao}'")

    funcao_calculo = _FUNCOES_CALCULO[posicao_chave] #a posicao informada apontará para o calculo de nota correspondente
    pesos = PESOS_POR_POSICAO[posicao_chave] #a posicao informada apontará para o peso das notas da posicao

    df_avaliado = funcao_calculo(dados) #funcao_calculo corresponde a um "calcular_notas_..."
    df_avaliado['Nota Final'] = (calcular_nota_final(df_avaliado, pesos) * df_avaliado['Peso da Liga']).round(2) #cria a nova coluna e realiza o calculo da nota final

    return df_avaliado

#função para calcular a nota final, utilizando um dicionario para atribuir o peso para cada nota de estatistica
def calcular_nota_final(df, pesos):
    nota_final = 0
    for coluna_nota, peso in pesos.items():
        nota_final += df[coluna_nota] * peso
    return nota_final