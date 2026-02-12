## Primeira transação diária de cada cliente

# %%
import pandas as pd
# %%
transacoes = pd.read_csv('../data/transacoes.csv', sep=';')
# %%
transacoes['Data'] = pd.to_datetime(transacoes['DtCriacao']).dt.date
# %%
transacoesDiarias = transacoes.sort_values(by=['IdCliente','DtCriacao'], ascending=[True, True]).drop_duplicates(subset=['IdCliente', 'Data'])
# %%
transacoesDiarias
# %%
