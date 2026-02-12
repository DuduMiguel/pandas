## Crie uma coluna nova “twitch_points” que eh resultado da multiplicação do saldo de pontos 
# e a marcação da twitch

# %% 
import pandas as pd

# %%
clientes = pd.read_csv('../../data/clientes.csv', sep=';')
clientes.head()
# %%
clientes['twitch_points'] = (clientes['flTwitch'] * clientes['qtdePontos'])
clientes[['flTwitch', 'qtdePontos', 'twitch_points']]
# %%
