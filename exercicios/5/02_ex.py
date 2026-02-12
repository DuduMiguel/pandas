## Aplique o log na coluna de saldo de pontos, criando uma coluna nova

# %%
import pandas as pd
import numpy as np

# %%

clientes = pd.read_csv('../../data/clientes.csv', sep=';')

# %%

clientes['logPontos'] = (np.log(clientes['qtdePontos']+1))
clientes[['qtdePontos', 'logPontos']].head(5)

# %%
