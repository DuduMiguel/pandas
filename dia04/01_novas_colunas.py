# %%

import pandas as pd
import numpy as np
# %%

clientes = pd.read_csv('../data/clientes.csv', sep=';')
clientes

# %%
clientes['pontos100'] = clientes['qtdePontos'] + 100
# %%
clientes
# %%
clientes['flEmTw'] = (clientes['flEmail']) | (clientes['flTwitch'])
clientes
# %%
clientes['LogPontos'] = np.log(clientes['qtdePontos']+1)
clientes['LogPontos'].describe()
# %%
import matplotlib.pyplot as plt

plt.hist(clientes['LogPontos'])
plt.grid(True)
plt.show()
# %%
