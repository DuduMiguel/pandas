# %%
import pandas as pd

# %%
df = pd.read_csv('../dia09/homicidios_consolidado.csv', sep=';')

# %%
df_stack = df.set_index(['nome', 'período']).stack().reset_index()
df_stack.columns = ['nome', 'período', 'metrica', 'valor']
df_stack.head()

# %%

df_pivot = df_stack.pivot_table(values='valor', index='nome', columns='metrica', aggfunc=['mean'])
df_pivot.head()

# %%
df_pivot2 = df_stack.pivot_table(values='valor', index=['nome', 'período'], columns='metrica')
df_pivot2

# %%
