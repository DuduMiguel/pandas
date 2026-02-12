# Selecione a primeira transação diária de cada cliente.


# %%
import pandas as pd

# %%
transacoes = pd.read_csv('../../data/transacoes.csv', sep=';')

# %%
transacoes['dt'] = pd.to_datetime(transacoes['DtCriacao']).dt.normalize()

# %%

transacoesDiarias = transacoes.sort_values(by=['IdCliente','dt'], ascending=True).drop_duplicates(subset=['IdCliente', 'dt'])[['IdTransacao', 'IdCliente', 'dt']]
transacoesDiarias
# %%
