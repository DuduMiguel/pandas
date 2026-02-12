# %%
import pandas as pd
import os
# %%

def read_files(file:str):
    file = (pd.read_excel(f'../data/ipea/{file}.xlsx')
     .rename(columns={'valor': file})
     .drop(['cod'], axis=1)
     .set_index(['nome', 'período']))

    return file
# %%

files = os.listdir('../data/ipea')
files
# %%

dfs = []
for i in files:
    file = i.split('.')[0]
    dfs.append(read_files(file))

# %%

homicidios_full = pd.concat(dfs, axis=1).reset_index().sort_values(['período','nome'])
homicidios_full
# %%

homicidios_full.to_csv('homicidios_consolidado.csv', index=False, sep=';')
# %%
