# %%
import pandas as pd
idades = [22,24,23]
nomes = ['Dudu', 'Lari', 'Leti']
indices = ['ab22e1', 'cvw24aw', 'm69sp3']
# %%
series_idades = pd.Series(idades)
series_nomes = pd.Series(nomes)
# %%
df = pd.DataFrame(index=indices)
df['idade'] = series_idades
df['nome'] = series_nomes
df
print(df.loc[['ab22e1']])
print(df.iloc[[0]])
# %%
print(df['nome'])
 # %%
print(df.iloc[1])
# %%
