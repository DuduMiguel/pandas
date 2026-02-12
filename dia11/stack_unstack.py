# %%
import pandas as pd

# %%

df = pd.read_csv('../dia09/homicidios_consolidado.csv', sep=';')
df.head()
# %%

df_stack = df.set_index(['nome', 'período']).stack().reset_index()
df_stack.columns = ['nome', 'período', 'metrica', 'valor']
df_stack.head()
# %%

df_unstack = df_stack.set_index(['nome', 'período', 'metrica']).unstack().reset_index()
metricas = df_unstack.columns.droplevel(0).tolist()[2:]
df_unstack.columns = ['nome', 'período'] + metricas
df_unstack.head()
# %%

# %%
