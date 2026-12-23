import pandas as pd
from pathlib import Path
import json

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

path_name = Path(__file__).parent.parent/'data'/'weather_data.json'
#acima, é basicamente isso '.../data/weather_data.json' de uma forma mais profissional para evitar erros

def create_daframe(path_name:str) -> pd.DataFrame:
    logging.info("-> Criando Dataframe de arquivos JSON...")
    path = path_name

    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado:{path}") #arquivo nn encontrado 

    with open(path) as f:
        data = json.load(f)

    df = pd.json_normalize(data)
    logging.info(f"\n Dataframe criado com {len(df)} linha(s)")
    return df

def normalize_wather_columns(df: pd.Dataframe) -> pd.Dataframe:
    df_wather = pd.jjson_normalize(df['weather'].apply(lambda x: x[0]))
    #passa por cada linha da coluna weather e pega o primeiro elemento da lista (x[0]) e normaliza os dados em um dataframe separado
    df_wather = df_wather.rename(columns={
        'id': 'weather_id',
        'main': 'weather_main', 
        'description': 'weather_description',
        'icon': 'weather_icon'
        })    
    df = pd.concat([df, df_wather], axis=1)
    logging.info(f"\n Colunas de 'weather' normalizadas com sucesso! - {len(df.columns)} coluna(s) adicionada(s)")
    return df

def drop_columns(df: pd.DataFrame, columns_names: list[str]) -> pd.DataFrame:
    logging.info(f"\n Removendo colunas desnecessárias: {columns_names}")
    df = df.drop(columns=columns_names)
    logging.info(f"\n Colunas removidas com sucesso! - {len(df.columns)} coluna(s) restante(s)")
    return df
     