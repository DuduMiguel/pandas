# %%

import pandas as pd

# %%
transacoes = pd.read_csv('../../data/transacoes.csv', sep=';')
transacoes.head(2)
# %%
transacoes['data'] = pd.to_datetime(transacoes['DtCriacao']).dt.normalize()
transacoes
# %%
transacoes[transacoes['data'] == '2025-02-01'][['IdTransacao']].count()
# %%
