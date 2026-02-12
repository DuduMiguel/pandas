# %%
import pandas as pd
# %%
dict = {
    "nomes" : ["Miguel", "Laura", "Pedro"],
    "idades": [14, 22, 31],
}
# %%
df = pd.DataFrame(dict)
df
# %%
df['nomes'].iloc[0]
# %%
