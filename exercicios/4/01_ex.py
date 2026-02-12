# Quantos clientes tem vínculo com a Twitch?

# %%
import pandas as pd

# %%
clientes = pd.read_csv('../../data/clientes.csv', sep=';')
clientes.head()
# %%
clientes[['flTwitch']].sum()
# %%
