# %%

import pandas as pd

# %%

df = pd.read_csv('../data/clientes.csv', sep=';')

# %%

df['qtdePontos'].astype(float)

# %%
df['DtCriacao'] = pd.to_datetime(df['DtCriacao'].replace({
    '0000-00-00 00:00:00.000' : '2026-01-20 10:00:00.000'
}))
df['DtCriacao']

# %% acessando o ano depois da conversão
df['DtCriacao'].dt.year
# %%
