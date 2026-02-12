# %%

import pandas as pd 

# %%

df = pd.read_csv('../data/clientes.csv', sep=';')
df
# %%
filtro = df['qtdePontos'] >= 500
clientes_100 = df[filtro].copy()
clientes_100['flag1'] = 1
clientes_100
# %%
filtro = df['qtdePontos'] >= 500
df = df[filtro]
df
# %%
