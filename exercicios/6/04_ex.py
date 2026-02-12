## Quem teve mais transações de Streak?

# %% 
import pandas as pd

# %%

transacoes = pd.read_csv('../../data/transacoes.csv', sep=';')
transacoes.head()

#%%

transacao_produto = pd.read_csv('../../data/transacao_produto.csv', sep=';')
transacao_produto.head()

#%%

produtos = pd.read_csv('../../data/produtos.csv', sep=';')
produtos.head()

# %%
produto = produtos[produtos['DescNomeProduto'] == 'Presença Streak']
produto
# %%
top_streak = (transacoes.merge(right=transacao_produto, on='IdTransacao', how='left').
              merge(right=produto, on='IdProduto', how='inner').  
              groupby(by=['IdCliente'], as_index=False).agg(
                  totalTrans=('IdTransacao', 'count')
              ).
              sort_values(by=['totalTrans'], ascending=False).
              head(1)
             )

top_streak
# %%
