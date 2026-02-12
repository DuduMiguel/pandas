# quem tem mais streak?
# %%
import pandas as pd
# %%
transacoes = pd.read_csv('../../data/transacoes.csv', sep=';')
transacoes.head(2)
#%%
transacao_produto = pd.read_csv('../../data/transacao_produto.csv', sep=';')
transacao_produto.head(2)
#%%
produtos = pd.read_csv('../../data/produtos.csv', sep=';')
produtos.head(2)
# %%
produto = produtos[produtos['DescNomeProduto'] == 'Presença Streak']
produto
# %%
tb_full = (transacoes.merge(right=transacao_produto, on='IdTransacao', how='left')
                     .merge(right=produto, on='IdProduto', how='inner')
                     .groupby(by='IdCliente', as_index=False)[['IdTransacao']].count()
                     .sort_values(by='IdTransacao', ascending=False)
                     .head(1)
          ) 

tb_full
# %%
