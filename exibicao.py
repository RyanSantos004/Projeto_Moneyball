import pandas as pd

#classe focada na exibição e formatação dos dados
class ExibirDados:

    #metodo para formatar a tabela com os calculos das estatisticas, selecionando as colunas escolhidas
    def formata_tabela_por_posicao(self, df: pd.DataFrame):
        df = df.copy()
        colunas_iniciais = df.loc[:, 'Jogador': 'Salário'] #colunas inicias com as informações do jogador
        colunas_finais = df.loc[:, 'Jogos Completos': 'Nota Final'] #colunas finais com as notas das estatisticas (representa o exato intervalo com as novas colunas)
        df_unido = pd.concat([colunas_iniciais, colunas_finais], axis=1) #união das colunas escolhidas
        df_unido = df_unido.sort_values(by="Nota Final", ascending=False).reset_index(drop=True) #ordenação em ordem decrescente do data frame com base na coluna nota final
        return df_unido

    #metodo para exibir apenas uma quantidade escolhida de jogadores no data frame
    def exibir_tabela(self, df: pd.DataFrame, limite: int = 30):
        print(df.head(limite))