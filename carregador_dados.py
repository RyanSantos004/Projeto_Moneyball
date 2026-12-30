import pandas as pd

#classe que tem o objetico de fazer a inicialização dos dados
class CarregadorDados:
    #construtor que recebe já recebe os pesos de cada liga e define o peso padrao de uma liga que nao conste no dicionario
    def __init__(self, pesos_ligas: dict, peso_padrao: float = 0.75):
        self.pesos_ligas = pesos_ligas
        self.peso_padrao = peso_padrao

    #metodo para carregar o arquivo, apenas informando seu endereço
    def carregar_arquivo(self, caminho_arquivo: str):
        dados = pd.read_csv(caminho_arquivo, sep=';')
        dados = self.adicionar_colunas_base(dados)
        return dados

    #metodo que adiciona colunas fundamentais que não vem no arquivo
    def adicionar_colunas_base(self, df: pd.DataFrame):
        df = df.copy()
        df['Jogos Completos'] = round(df['Minutos']/90, 0) #retorna o número de jogos completos (não necessariamente o jogador fez todos os 90min desses jogos, é um calculo baseado no numero de minutos jogados)
        #recebe o peso da liga, para o calculo da nota final (ligas mais fracas, tem um peso menor e vice-versa)
        df['Peso da Liga'] = df['Divisão'].map(self.pesos_ligas).fillna(self.peso_padrao) # Valor padrão caso apareça alguma liga fora da lista
        return df



