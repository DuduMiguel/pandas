# %%
import pandas as pd
import requests
# %% 
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

url = 'https://pt.wikipedia.org/wiki/Unidades_federativas_do_Brasil'

response = requests.get(url, headers=headers)

response.raise_for_status()

df = pd.read_html(response.text)

ufs = df[1]

ufs
# %%
ufs.dtypes
# %%
def str_to_float(num):
    return float(num.replace(' ','').replace(',','.').replace('\xa0', ''))
# %%
ufs['PIB per capita (R$) (2015)'] = ufs['PIB per capita (R$) (2015)'].apply(str_to_float)
ufs['PIB per capita (R$) (2015)']
# %%
ufs['Área (km²)'] = ufs['Área (km²)'].apply(str_to_float)
ufs['Área (km²)']
# %%
ufs['População (Censo 2022)'] = ufs['População (Censo 2022)'].apply(str_to_float)
ufs['População (Censo 2022)']
# %%
ufs['PIB (2015)'] = ufs['PIB (2015)'].apply(str_to_float)
ufs['PIB (2015)']
# %%
def str_to_years(num):
    return float(num.replace(',','.').replace(' anos', ''))
# %%
ufs['Expectativa de vida (2016)'] = ufs['Expectativa de vida (2016)'].apply(str_to_years)
# %%
ufs['Expectativa de vida (2016)']
# %%

def porcetagem(num):
    num = float(num.replace(',','.').replace('%',''))
    num = num/100
    return round(num,2)

ufs['Alfabetização (2016)'] = ufs['Alfabetização (2016)'].apply(porcetagem)
ufs['Alfabetização (2016)']

# %%
def pormil(num):
    num = float(num.replace(',','.').replace('‰',''))
    num = num/1000
    return round(num,3)

ufs['Mortalidade infantil (2016)'] = ufs['Mortalidade infantil (2016)'].apply(pormil)
ufs['Mortalidade infantil (2016)']
# %%

def regioes_brasil(estado):
    if estado in ['AC', 'AP', 'AM', 'PA', 'RO', 'RR', 'TO']:
        return 'Norte'
    elif estado in ['AL', 'BA', 'CE', 'MA', 'PB', 'PE', 'PI', 'RN', 'SE']:
        return 'Nordeste'
    elif estado in ['DF', 'GO', 'MT', 'MS']:
        return 'Centro-Oeste'
    elif estado in ['ES', 'MG', 'RJ', 'SP']:
        return 'Sudeste'
    elif estado in ['PR', 'RS', 'SC']:
        return 'Sul'

ufs['Região'] = ufs['Abreviação'].apply(regioes_brasil)
ufs[['Abreviação','Região']]
# %%

def classificacao(linha):
    if (linha['PIB per capita (R$) (2015)'] > 30000
        and linha['Mortalidade infantil (2016)'] < 0.015
        and linha['IDH (2010)'] > 700):
            return 'Boa'
    else:
            return 'Ruim'
        

ufs['Classificação'] = ufs.apply(classificacao, axis=1)

# %%
ufs[['PIB per capita (R$) (2015)','Mortalidade infantil (2016)','IDH (2010)', 'Classificação']]
#%%
ufs
# %%
