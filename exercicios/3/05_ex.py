## Qual o saldo de pontos do cliente na 10a posição (sem ordenar) do arquivo clientes.csv ?

# %%
import pandas as pd

# %%
clientes = pd.read_csv('../data/clientes.csv', sep=';')
clientes.head(2)
# %%
clientes.groupby(by='idCliente', as_index=False)[['qtdePontos']].sum().loc[[10]]
# %%