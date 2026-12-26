import pandas as pd
from pesos_ligas import pesos

url = r'C:\Users\ryans\OneDrive\Documentos\Sports Interactive\Football Manager 27\FM27PlayerExport by vinteset\Exports CSV\recrutamento_base_de_dados_de_jogadores_export_20261222_135112.csv'

dados = pd.read_csv(url, sep=';')

#recebe o peso da liga, para o calculo da nota final (ligas mais fracas, tem um peso menor e vice-versa)
dados['Peso da Liga'] = dados['Divisão'].map(pesos).fillna(0.75) # Valor padrão caso apareça alguma liga fora da lista

#função para normalizar estatisticas onde quanto maior o número, melhor.
def normalizar_notas_estatistica_positiva(estatistica_escolhida):
    minimo = estatistica_escolhida.min()
    maximo = estatistica_escolhida.max()

    if maximo == minimo:
        return 0.0
    return round(((estatistica_escolhida - minimo) / (maximo - minimo)) * 10, 2)

#função para calcular notas de zagueiros
def calcular_notas_zagueiros(dados):
    df = dados.copy()

    #calculo da nota da porcentagem dos cabeceios certos
    df['Porcentagem Cabeceios Certos'] = round((df['Cabs'] / df['Cab A']) * 100, 2)
    df['Nota Cabeceios Certos'] = normalizar_notas_estatistica_positiva(df['Porcentagem Cabeceios Certos'])

    #calculo da nota da porcentagem dos desarmes certos
    #calculo da nota das interceptações por /90
    #calculo da nota da porcentagem dos passes certos
    #calculo da nota da porcentagem dos passes em progressão
    #calculo da nota do número de faltas comedidas por /90

    #criação da coluna Nota final, que calcula as notas multiplicando pelo peso da liga
    df['Nota Final'] = round(df['Nota Cabeceios Certos'] * df['Peso da Liga'], 2)
    df = df.sort_values('Nota Final', ascending=False) #ordem decrescente

    return df