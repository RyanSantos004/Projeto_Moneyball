import pandas as pd
from pesos_ligas import pesos #arquivo pesos_ligas armazena a variavel pesos, que atribui um peso a cada liga para os calculos
import notas #arquivo de calculos das notas de cada posição

url = "estatisticas_extraidas_do_fm27.csv"

dados = pd.read_csv(url, sep=';')

#recebe o peso da liga, para o calculo da nota final (ligas mais fracas, tem um peso menor e vice-versa)
dados['Peso da Liga'] = dados['Divisão'].map(pesos).fillna(0.75) # Valor padrão caso apareça alguma liga fora da lista

dados_zagueiros = notas.calcular_notas_zagueiros(dados)

print(notas.calcular_notas_zagueiros(dados_zagueiros))

