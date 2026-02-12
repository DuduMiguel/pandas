# Como podemos calcular as estatísticas descritivas dos pontos das transações de cada usuário?

# %%
import pandas as pd

# %%

transacoes = pd.read_csv('../../data/transacoes.csv', sep=';')
transacoes.head()

# %%
estatisticas = transacoes.groupby(by=['IdCliente'])[['QtdePontos']].describe()
estatisticas
# %%


# %%

clientes = pd.read_csv('../../data/clientes.csv', sep=';')
# %%
redes_sociais = ['flEmail','flTwitch','flYouTube','flBlueSky','flInstagram']
clientes['flag'] = clientes[redes_sociais].any(axis=1).astype(int)
# %%
clientes
# %%
