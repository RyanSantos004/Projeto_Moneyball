import pandas as pd
from pesos_ligas import pesos #arquivo pesos_ligas armazena a variavel pesos, que atribui um peso a cada liga para os calculos
from pesos_notas_posicoes import pesos_notas_zagueiros #arquivo pesos_notas_posicoes armazena variaveis dos pesos das notas das estatisticas da posicao
import notas #arquivo de calculos das notas de cada posição
import plotly.express as px #criação de graficos

url = "estatisticas_comp_extraidas_do_fm27.csv"
dados = pd.read_csv(url, sep=';')

dados['Jogos Completos'] = round(dados['Minutos']/90, 0) #retorna o número de jogos completos (não necessariamente o jogador fez todos os 90min desses jogos, é um calculo baseado no numero de minutos jogados)

#recebe o peso da liga, para o calculo da nota final (ligas mais fracas, tem um peso menor e vice-versa)
dados['Peso da Liga'] = dados['Divisão'].map(pesos).fillna(0.75) # Valor padrão caso apareça alguma liga fora da lista

dados_zagueiros = notas.calcular_notas_zagueiros(dados) #calcula as notas com base na posiçãp (zagueiro)
dados_zagueiros['Nota Final'] = round(notas.calcular_nota_final(dados_zagueiros, pesos_notas_zagueiros) * dados_zagueiros['Peso da Liga'], 2) #atribui a nota final com base nas notas anteriores
dados_zagueiros = notas.formatar_df_zagueiros(dados_zagueiros) #formata o data frame apenas com as colunas necessarias da posição escolhida

grafico_zag = px.scatter(data_frame = dados_zagueiros.head(30), x = '% Cabeceios Certos', y = '% Desarmes Certos', text = 'Jogador', size = 'Nota Final')
grafico_zag.show()
#dados_zagueiros.to_csv('dados_completos_dev.csv', index=False, sep=';')

