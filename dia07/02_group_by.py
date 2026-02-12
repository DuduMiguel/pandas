# %%
import pandas as pd

transacoes = pd.read_csv('../data/transacoes.csv', sep=';')
transacoes.head()
# %%
transacoes.groupby(by=['IdCliente'], as_index=False)[['IdTransacao']].count()
# %%
estatiticas = transacoes.groupby(by=['IdCliente'], as_index=False).agg({
    'IdTransacao' : ['count'],
    'QtdePontos' : ['sum', 'mean']
})
# %%
estatiticas.columns = ['IdCliente', 'QntdTransacoes', 'TotalPontos', 'Media']
estatiticas['Media'] = round(estatiticas['Media'], 2)
# %%
estatiticas.head()
# %%
