# %%
import pandas as pd
import requests
# %%
df = pd.read_csv('../data/clientes.csv', sep=';')
df
# %%
df.to_excel("clientes.xlsx", index=False)
# %%
df2 = pd.read_excel('clientes.xlsx')
df2
# %%
