# %%
import pandas as pd

clientes = pd.read_csv('../data/clientes.csv', sep=';')
clientes
# %%
clientes['flTwitch'].sum()
# %%
clientes['flTwitch'].mean()
# %%
clientes.groupby(by=['idCliente'], as_index=False).agg({'qtdePontos': ['sum']})
# %%
clientes.groupby(by=['idCliente'], as_index=[False]).sum()[['qtdePontos']]
# %%
colunasNumericas = clientes.dtypes[~(clientes.dtypes == 'object')].index.tolist()
# %%
clientes[colunasNumericas].describe()
# %%
clientes.groupby(by=['idCliente']).sum()[colunasNumericas]
#%%
clientes.groupby(by=['idCliente']).sum()[['qtdePontos']]
# %%
