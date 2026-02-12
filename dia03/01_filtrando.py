# %% 
import pandas as pd

# %%

df = pd.read_csv('../data/transacoes.csv', sep=';')
df
# %% filtro

filtro = ( df['QtdePontos'] >= 50 ) & (df['QtdePontos'] <= 100 )
df = df[filtro]
df[['IdTransacao', 'QtdePontos']]
# %%
