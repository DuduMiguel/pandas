# %%

import pandas as pd

# %%

df = pd.read_csv('../data/clientes.csv', sep=';')
df


# %% mostrando os 5 primeiros dados
df.head()

# %% mostrando os 5 ultimos dados
df.tail()

# %% traz N dados aleatorios
df.sample(10)

# %% retorna uma tupla (linhas, colunas)
df.shape

# %% retorna uma lista que contem o nome das colunas
df.columns

# %% mostra os indices
df.index

# %% informações sobre colunas, tipo, memória,...
df.info(memory_usage='deep') #mostra a memoria ocupada pelo df

# %% uma série (coluna x tipo)
df.dtypes
# %%
