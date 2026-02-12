## Qual a quantidade média de redes sociais dos usuários? E a Variância? E o máximo?

# %%
import pandas as pd

# %%

clientes = pd.read_csv('../../data/clientes.csv', sep=';')

# %%

redes_sociais = ['flEmail','flTwitch','flYouTube','flBlueSky','flInstagram']

# %%

clientes['qtd_redes'] = clientes[redes_sociais].sum(axis=1)

# %%
media = clientes['qtd_redes'].mean()
media
# %%
variancia = clientes['qtd_redes'].var()
variancia
# %%
max = clientes['qtd_redes'].max()
max
# %%
