import pandas as pd

url = r'C:\Users\ryans\OneDrive\Documentos\Sports Interactive\Football Manager 27\FM27PlayerExport by vinteset\Exports CSV\recrutamento_base_de_dados_de_jogadores_export_20261222_135112.csv'

dados = pd.read_csv(url, sep=';')

#Descrição resumido de quem é o atleta
dados['Descrição do atleta'] = dados['Nação'] + ' em ' + dados['Divisão']

#atribuição dos pesos das ligas (servirá para o calculo de quanto valerá a nota final do jogador baseado nas estatisticas)
pesos = {
    'Série A': 1.00,                        # Brasil
    'Liga Profesional de Fútbol': 0.94,     # Argentina
    'LigaPro Serie A': 0.90,                # Equador
    'Liga BetPlay': 0.90,                   # Colombia
    'Série B': 0.88,                        # Segunda divisão do Brasil
    'Liga AUF Uruguaya': 0.86,              # Uruguai
    'Liga de Primera': 0.86,                # Chile
    'Primera División': 0.86,               # Paraguai
    'Liga 1': 0.82,                         # Peru
    'División Profesional': 0.80            # Bolívia
}

dados['Peso da Liga'] = dados['Divisão'].map(pesos).fillna(0.75) # Valor padrão caso apareça alguma liga fora da lista

#calculo porcentagem cabeceios certos
dados['Porcentagem Cabeceios Certos'] = round((dados['Cabs'] / dados['Cab A']) * 100, 2)

print(dados)