## Qual é o id de cliente que tem maior saldo de pontos? E o menor?

# %%
import pandas as pd

# %%

clientes = pd.read_csv('../../data/clientes.csv', sep=';')
clientes.head()
# %%
##maiorSaldo
maior = clientes.sort_values(by='qtdePontos', ascending=False)
maior.head(1)
# %%
menor = clientes.sort_values(by='qtdePontos', ascending=True)
menor.head(1)
# %%
