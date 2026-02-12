## Quais são os usuários que mais fizeram transações? Considere os 10 primeiros.

# %%
import pandas as pd

# %%

transacoes = pd.read_csv('../../data/transacoes.csv', sep=';')

# %%

top10 = transacoes.groupby(by=['IdCliente'], as_index=False).agg(
    qtdTransac=('IdTransacao', 'count')
).sort_values(by=['qtdTransac'], ascending=False).head(10)
# %%
top10
# %%
