## Qual a média de transações / dia?

# %%
import pandas as pd

# %%

transacoes = pd.read_csv('../../data/transacoes.csv', sep=';')

# %%

transacoes['Dt'] = pd.to_datetime(transacoes['DtCriacao']).dt.normalize()

# %%
media_transacoes_dia = transacoes.groupby(by=['Dt'])['IdTransacao'].count().mean()
                                                                          
round(float(media_transacoes_dia), 2)
# %%
