# %%
import pandas as pd

# %%

df = pd.read_csv('../data/transacoes.csv', sep=';')
df

#%%
df.shape
# %%
df.info(memory_usage='deep')
# %%
df.dtypes
# %% renomeando colunas
dfRename = df.rename(columns={
    'QtdePontos' : 'QtPontos'
})
# %%
dfRename
# %% acessando uma coluna especifica
df[['IdCliente', 'QtdePontos']]
# %%
df[['IdCliente', 'QtdePontos']].head()
# %%
df[['IdCliente','IdTransacao','QtdePontos']].head()
# %%
colunas = list(df.columns)
colunas.sort()
colunas
# %%
df = df[colunas]
df
# %%
