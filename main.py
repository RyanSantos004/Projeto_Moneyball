import pandas as pd
from pesos_ligas import pesos #arquivo pesos_ligas armazena a variavel pesos, que atribui um peso a cada liga para os calculos
from pesos_notas_posicoes import pesos_notas_zagueiros #arquivo pesos_notas_posicoes armazena variaveis dos pesos das notas das estatisticas da posicao
from carregador_dados import CarregadorDados
from exibicao import ExibirDados
import notas #arquivo de calculos das notas de cada posição
import plotly.express as px #criação de graficos

carregador = CarregadorDados(pesos)
exibir = ExibirDados()

dados = carregador.carregar_arquivo("estatisticas_comp_extraidas_do_fm27.csv")

dados_zagueiros = notas.calcular_notas_zagueiros(dados) #calcula as notas com base na posiçãp (zagueiro)
dados_zagueiros['Nota Final'] = round(notas.calcular_nota_final(dados_zagueiros, pesos_notas_zagueiros) * dados_zagueiros['Peso da Liga'], 2) #atribui a nota final com base nas notas anteriores

dados_zagueiros = exibir.formata_tabela_por_posicao(dados_zagueiros)
exibir.exibir_tabela(dados_zagueiros)

#grafico_zag = px.scatter(data_frame = dados_zagueiros.head(30), x = '% Cabeceios Certos', y = '% Desarmes Certos', text = 'Jogador', size = 'Nota Final')
#grafico_zag.show()
#dados_zagueiros.to_csv('dados_completos_dev.csv', index=False, sep=';')

