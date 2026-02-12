# %% 

import pandas as pd

# %%

clientes = pd.read_csv('../data/clientes.csv', sep=';')

# %%

clientes.dropna(how='all') ## Dropa se pelo menos uma linhas for NA

# %%

exemplo = {
    "nome": ["Teo", "Ana", "Nah", "Leo"],
    "idade": [32,None,35,None],
    "salario" : [2345,4533,None, 4533]
}

teste = pd.DataFrame(exemplo)

teste.dropna(subset=['idade'])
# %%

teste['salario'].fillna(0)
# %%
teste.fillna({'nome':'fulano', 'idade':0})
# %%
