## Qual usuário teve maior quantidade de pontos debitados?

# %% 
import pandas as pd

# %%
transacoes = pd.read_csv('../../data/transacoes.csv', sep=';')

# %%

pontosDebitados = (transacoes[transacoes['QtdePontos'] < 0].
                   groupby(by=['IdCliente'], as_index=False).agg(
                       pontosDeb=('QtdePontos', 'sum')
                   ).
                   sort_values(by=['pontosDeb'], ascending=True).
                   head(1) 
                )

pontosDebitados['pontosDeb'] = (pontosDebitados['pontosDeb'] * -1)
pontosDebitados