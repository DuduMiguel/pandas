# %%
import pandas as pd
import math as mt
transacoes = pd.read_csv('../data/transacoes.csv', sep=';')
transacoes.head()

# %%

def amplitude(x:pd.Series):
    amplitude = x.max() - x.min()
    media = x.mean()
    return mt.sqrt((amplitude - media) ** 2)
# %%
summary = transacoes.groupby(by=['IdCliente'], as_index=False).agg({
    'IdTransacao' : ['count'],
    'QtdePontos' : ['sum', 'mean', amplitude]
})

# %%
summary.columns = ['IdCliente', 'QntdTransacoes', 'TotalPontos', 'Media', 'Amplitude']
summary
# %%

def arredonda(x):
    return round(x,2)
summary[['Media', 'Amplitude']] = summary[['Media', 'Amplitude']].apply(arredonda)

# %%
summary
# %%

def life_time(x:pd.Series):
    datas = pd.to_datetime(x).dt.date
    data_diff = (datas.max() - datas.min())
    return data_diff

transacoes.groupby(by=['IdCliente'], as_index=False).agg({
    'IdTransacao' : ['count'],
    'QtdePontos' : ['sum', 'mean', amplitude],
    'DtCriacao' : [life_time]
})
# %%
