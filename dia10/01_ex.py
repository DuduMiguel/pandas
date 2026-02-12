# %%
import pandas as pd
import sqlalchemy

# %%
def classifica(num:int):
    if num >= 100:
        return 'impecavel'
    elif num >= 50:
        return 'otimo'
    else:
        return 'bom'

# %%

with open('query.sql') as open_file:
    query = open_file.read()

query

# %%

engine = sqlalchemy.create_engine('sqlite:///../data/database.db')

# %%

df = pd.read_sql_query(sql=query, con=engine)
df.head()
# %%
df['classificacao'] = df['QtdTrans'].apply(classifica)
df
# %%
df.to_sql(name='classificacao_transacoes', con=engine, index=False, if_exists='replace')
# %%
