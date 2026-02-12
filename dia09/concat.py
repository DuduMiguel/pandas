# %%

import pandas as pd

df1 = pd.DataFrame({
    'nome' : ['Du', 'Dudu', 'Edu'],
})

df2 = pd.DataFrame({
    'idade' : [22,23,24],
})

# %%
pd.concat([df1, df2], axis=1)
# %%
