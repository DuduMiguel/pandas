# Quantos clientes tem um saldo de pontos maior que 1000?

#%%
import pandas as pd
# %%
clientes = pd.read_csv('../../data/clientes.csv', sep=';')
clientes.head(2)
# %%
filtro = (clientes['qtdePontos'] > 1000)
top_clientes = clientes[filtro]
top_clientes[['idCliente', 'qtdePontos']]
# %%
