import pandas as pd
from pesos_ligas import pesos #arquivo pesos_ligas armazena a variavel pesos, que atribui um peso a cada liga para os calculos
from pesos_notas_posicoes import PESOS_POR_POSICAO #arquivo pesos_notas_posicoes armazena variaveis dos pesos das notas das estatisticas da posicao
from carregador_dados import CarregadorDados
from exibicao import ExibirDados
import notas #arquivo de calculos das notas de cada posição
import plotly.express as px #criação de graficos

carregador = CarregadorDados(pesos)
exibir = ExibirDados()

dados_completos_goleiros = carregador.carregar_arquivo("estatisticas_goleiros_extraidas_do_fm27.csv")
dados_completos_zagueiros = carregador.carregar_arquivo("estatisticas_comp_extraidas_do_fm27.csv")

dados_goleiros = notas.identificar_posicao(dados_completos_goleiros, 'goleiro')
dados_zagueiros = notas.identificar_posicao(dados_completos_zagueiros, 'zagueiro')

dados_goleiros = exibir.formata_tabela_por_posicao(dados_goleiros)
exibir.exibir_tabela(dados_goleiros)

#grafico_zag = px.scatter(data_frame = dados_zagueiros.head(30), x = '% Cabeceios Certos', y = '% Desarmes Certos', text = 'Jogador', size = 'Nota Final')
#grafico_zag.show()
#dados_goleiros.to_csv('dados_completos_dev.csv', index=False, sep=';')

