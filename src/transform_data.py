import pandas as pd
from pathlib import Path
import json

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

path_name = Path(__file__).parent.parent/'data'/'weather_data.json'
#acima, é basicamente isso '.../data/weather_data.json' de uma forma mais profissional para evitar erros
columns_names_to_drop = ['weather', 'weather_icon', 'sys.type']
columns_names_to_rename = {
        "base": "base",
        "visibility": "visibility",
        "dt": "datetime",
        "timezone": "timezone",
        "id": "city_id", 
        "name": "city_name",
        "cod": "code",
        "coord.lon": "longitude",
        "coord.lat": "latitude",
        "main.temp": "temperature",
        "main.feels_like": "feels_like",
        "main.temp_min": "temp_min",
        "main.temp_max": "temp_max",
        "main.pressure": "pressure",
        "main.humidity": "humidity",
        "main.sea_level": "sea_level",
        "main.grnd_level": "grnd_level",
        "wind.speed": "wind_speed",
        "wind.deg": "wind_deg",
        "wind.gust": "wind_gust",
        "clouds.all": "clouds", 
        "sys.type": "sys_type",                 
        "sys.id": "sys_id",                
        "sys.country": "country",                
        "sys.sunrise": "sunrise",                
        "sys.sunset": "sunset",
        # weather_id, weather_main, weather_description 
    }
columns_names_to_normalize_datetime = ['datetime', 'sunrise', 'sunset']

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

def normalize_weather_columns(df: pd.DataFrame) -> pd.DataFrame:
    df_wather = pd.json_normalize(df['weather'].apply(lambda x: x[0]))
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
    df = df.drop(columns=columns_names, errors='ignore')
    logging.info(f"\n Colunas removidas com sucesso! - {len(df.columns)} coluna(s) restante(s)")
    return df

def raname_columns(df: pd.DataFrame, columns_names: dict[str, str]) -> pd.DataFrame:
    logging.info(f"\n Renomeando colunas: {columns_names}")
    df = df.rename(columns=columns_names)
    logging.info(f"\n Colunas renomeadas com sucesso! - {len(df.columns)} coluna(s) renomeada(s)")
    return df

def normalize_datetime_columns(df: pd.DataFrame, columns_names: list[str]) -> pd.DataFrame:
    logging.info(f"\n Normalizando colunas de data e hora: {columns_names}")
    for name in columns_names:
        df[name] = pd.to_datetime(df[name], unit='s', utc=True).dt.tz_convert('America/Bahia')
    logging.info(f"\n Coluna '{name}' normalizada com sucesso!")
    return df

def data_transformations():
    print("\n Iniciando transformação de dados...")
    df = create_daframe(path_name)
    df = normalize_weather_columns(df)
    df = drop_columns(df, columns_names_to_drop)
    df = raname_columns(df, columns_names_to_rename)
    df = normalize_datetime_columns(df, columns_names_to_normalize_datetime)    
    logging.info(f"\n Transformação de dados concluída com sucesso! - {len(df)} linha(s) e {len(df.columns)} coluna(s)")
    return df