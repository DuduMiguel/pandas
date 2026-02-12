# %% 
import pandas as pd

#%%
def parcela(linha):
    dt = linha['dtTransacao'] + pd.DateOffset(months=linha['numParcela'])
    dt = f'{dt.year}-{dt.month}'
    return dt

# %%
dados = {
    'idCliente': [1,2,1,2,3,4,3,1,2,3,1,1],
    'dtTransacao': ['2025-01-01', '2025-01-26', '2025-02-19', '2025-01-29', '2025-01-14', '2025-01-16', '2025-01-22', '2025-01-30', '2025-02-04', '2025-03-03', '2025-02-22', '2025-03-17'],
    'vlVenda': [3243, 423, 123, 543, 123, 65, 435, 234, 1237, 543, 9723, 1368],
    'qtParcelas': [4,2,1,2,2,1,3,1,5,5,7,2],
}

# %%
df = pd.DataFrame(dados)

# %%
df['dtTransacao'] = pd.to_datetime(df['dtTransacao'])

# %%
df['valorParcela'] = df['vlVenda'] / df['qtParcelas']

#%%
df['numParcela'] = df.apply(lambda linha: [i for i in range(linha['qtParcelas'])], axis=1)
df = df.explode(column='numParcela')

# %%
df['dataParcela'] = df.apply(parcela,axis=1)

#%%
df = df.groupby(by=['idCliente', 'dataParcela'], as_index=False)[['valorParcela']].sum().pivot_table(values='valorParcela', index='idCliente', columns='dataParcela', fill_value=0)
df

#%%
