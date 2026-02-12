# %%

import pandas as pd

# %%

clientes = pd.read_csv('../data/clientes.csv', sep=';')
clientes
# %%

top5 = (clientes.sort_values(by='qtdePontos', ascending=False).head(5)[['idCliente','qtdePontos']])
# %%
top5
# %%

exemplo = {
    "nome": ["Teo", "Ana", "Nah", "Leo"],
    "idade": [32,43,35,42],
    "salario" : [2345,4533,3245, 4533]
}

df = pd.DataFrame(exemplo)
df

# %%
ordenado = (df.sort_values(by=['salario', 'idade'], ascending=[False, True]))
ordenado
# %%
ordenado.loc[0]
# %%
ordenado.iloc[0]
# %%
