# %%
import pandas as pd
# %%
series_idades = pd.Series([20,30,40,50,10,25,33,41,67,32,11,26,63,34])

print(series_idades)
# %%
media_idades = series_idades.mean()
var_idades = series_idades.var()
summary_idades = series_idades.describe()
# %%
print(media_idades)
print(var_idades)
print(summary_idades)
# %%
