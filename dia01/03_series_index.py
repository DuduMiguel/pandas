# %%
import pandas as pd
# %%
idades = [22,24,23]

indices = ['Dudu', 'Lari', 'Leti']

series_idades = pd.Series(idades, index=indices)

##acessando por indices
print(series_idades['Lari'])

##acessando por posicao
print(series_idades.iloc[0])
# %%
