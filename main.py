import pandas as pd

url = r'C:\Users\ryans\OneDrive\Documentos\Sports Interactive\Football Manager 27\FM27PlayerExport by vinteset\Exports CSV\recrutamento_base_de_dados_de_jogadores_export_20261213_201801.csv'

dados = pd.read_csv(url, sep=';')
#informação geral do arquivo (linhas e colunas)
print(dados.shape)

#quais são as colunas
print(dados.columns)

#tipo de dados de cada uma das colunas
print(dados.info())