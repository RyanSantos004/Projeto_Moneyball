import pandas as pd
import matplotlib.pyplot as plt #gera graficos
import plotly.express as px

url = r'C:\Users\ryans\OneDrive\Documentos\Sports Interactive\Football Manager 27\FM27PlayerExport by vinteset\Exports CSV\recrutamento_base_de_dados_de_jogadores_export_20261213_201801.csv'

dados = pd.read_csv(url, sep=';')

#informação geral do arquivo (linhas e colunas)
#print(dados.shape)

#quais são as colunas
#print(dados.columns)

#tipo de dados de cada uma das colunas
#print(dados.info())

#coluna especifica
#print(dados['Distância'])

#apenas jogadores da serie A
#print(dados[dados['Des C'] == 'Série A'])

#agrupa as medias do valores numericos de cada liga
#print(dados.groupby('Des C').mean(numeric_only=True))

#agrupa as medias de passes chaves de cada liga em ordem crescente
"""print(dados.groupby('Des C')['Minutos'].mean().sort_values())

dados_passes_chave = dados.groupby('Des C')['Minutos'].mean().sort_values()

dados_passes_chave.plot(kind='barh', figsize=(14,10), color='purple')
plt.title('Média Passes Chave')
plt.xlabel('Passes Chave')
plt.tight_layout()  # Evita que os nomes no eixo Y fiquem cortados
plt.show()"""

#retorna um array com os nomes mencionados na coluna indicada
#print(dados['Des C'].unique())

ligas_desnecessarias = ['Liga BetPlay', 'Liga de Primera']

#retorno apenas com as ligas referenciadas no array - uso da crase pela separação do nome da coluna
#print(dados.query('@ligas_desnecessarias in `Des C`'))
#o inverso
#print(dados.query('@ligas_desnecessarias not in `Des C`'))

#criação de novo data frame sem ligas escolhidas
dados_sem_ligas_desnecessarias = dados.query('@ligas_desnecessarias not in `Des C`')
#print(dados_sem_ligas_desnecessarias['Des C'].unique())
#print(dados_sem_ligas_desnecessarias.head(10))

#porcentagem dos passes chave totais em cada uma das ligas, organizada em ordem alfabetica
#print(dados_sem_ligas_desnecessarias['Des C'].value_counts(normalize=True).to_frame().sort_values('Des C'))

#Criação de uma nova coluna, concatenando as informações já existentes
dados_sem_ligas_desnecessarias['Descrição do atleta'] = dados_sem_ligas_desnecessarias['Crt'] + \
                                                        ' no ' + dados_sem_ligas_desnecessarias['M Des']

"""criação de uma coluna de peso para calculo futuro
dados_sem_ligas_desnecessarias['Peso da Liga'] = dados_sem_ligas_desnecessarias['Des C'].apply(lambda x: 0.88 if x == "Série B" else 1.00)
print(dados_sem_ligas_desnecessarias)"""

#upgrade na ideia anterior
pesos = {
    'Série A': 1.00,               # Referência (Brasil)
    'Primera División': 0.94,      # Argentina
    'LigaPro Serie A': 0.90,       # Equador
    'Série B': 0.88,               # Segunda divisão do Brasil
    'Liga AUF Uruguaya': 0.86,     # Uruguai
    'Liga 1': 0.82,                # Peru
    'División Profesional': 0.80   # Bolívia
}

dados_sem_ligas_desnecessarias['Peso da Liga'] = dados_sem_ligas_desnecessarias['Des C'].map(pesos).fillna(0.75) # Valor padrão caso apareça alguma liga fora da lista

#retorna se a linha possui o valor referenciado. se = false, nao tem, true = tem
#print(dados_sem_ligas_desnecessarias['Crt'] == 'BRA')

#retorna apenas as linhas, agora em um dataframe com todas as informações, apenas da informação referenciada
#print(dados_sem_ligas_desnecessarias[dados_sem_ligas_desnecessarias['Crt'].isin(['BRA', 'ARG'])])

#com o .loc, se selecionam apenas a colunas que devem ser mostradas
#print(dados_sem_ligas_desnecessarias.loc[dados_sem_ligas_desnecessarias['Crt'].isin(['BRA', 'ARG']), 'Distância':'M Des'])

'''no processo de redução dos dados, uma coluna se tornar inutil, o .drop é útil para isso
dados_arg_e_bra = dados_sem_ligas_desnecessarias[dados_sem_ligas_desnecessarias['Crt'].isin(['BRA', 'ARG'])]
dados_arg_e_bra = dados_arg_e_bra.drop(columns= 'Crt')
print(dados_arg_e_bra)
'''

'''retorna o agrupamento de cada dado que se repete nas ligas, e o endereço em que estão
print(dados_sem_ligas_desnecessarias.groupby('Des C').groups)
'''

'''retorna um dataframe apenas com as linha do grupo seleciondao, no caso, o da serie a
print(dados_sem_ligas_desnecessarias.groupby('Des C').get_group('Série A'))
'''

#retorna a soma de uma coluna especifica, com base no agrupamento definido
dados_soma_idades = dados_sem_ligas_desnecessarias.groupby(['Crt', 'Des C'])[['T Desa']].sum()

#retorna a soma total com base no indice indicado
#print(dados_soma_idades.xs('ARG', level = 0))

#retorna o maior valor da operação anterior
#print(dados_soma_idades.xs('ARG', level = 0).max())

#retorna, com base na coluna "0", em qual liga a soma das idades é a maior (idmax)
#print(dados_soma_idades.groupby(level=0).idxmax())

#retorna, ao invés do nome da liga, o valor da soma
#print(dados_soma_idades.groupby(level=0).max())

'''processo de agrupamento de todas as informações anteriores
valor_soma_das_idades = dados_soma_idades.groupby(level=0).max() #apenas os valores
tabela_sumarizada = dados_soma_idades.groupby(level=0).idxmax()
tabela_sumarizada.insert(1, 'Soma das idades', valor_soma_das_idades)
print(tabela_sumarizada)
'''

'''remover texto de uma coluna especifica
dados_sem_ligas_desnecessarias['Col19'].replace('\,', '', regex = True)
dados_sem_virgula = dados_sem_ligas_desnecessarias'''

print(dados_sem_ligas_desnecessarias)

#dados_sem_ligas_desnecessarias(['Des C', ''])[['T Des']]
