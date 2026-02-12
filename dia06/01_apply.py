# %%
import pandas as pd

# %%
clientes = pd.read_csv('../data/clientes.csv', sep=';')

# %%

def get_id(id):
    return id.split('-')[-1]

clientes['novoId'] = clientes['idCliente'].apply(get_id)

# %%

clientes.head()
# %%

