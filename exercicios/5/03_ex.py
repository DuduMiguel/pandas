## Crie uma coluna que sinalize se a pessoa tem vínculo com alguma (qualquer uma)
#  plataforma de rede social.

# %%
import pandas as pd

# %%

clientes = pd.read_csv('../../data/clientes.csv', sep=';')

# %%
redes_sociais = ['flEmail','flTwitch','flYouTube','flBlueSky','flInstagram']

# %%

clientes['flSocial'] = clientes[redes_sociais].any(axis=1).astype(int)
clientes.head()
# %%
