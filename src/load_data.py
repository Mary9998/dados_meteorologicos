from sqlalchemy import create_engine, text  #biblioteca para conectar com o banco de dados, criar engine de conexão e executar comandos SQL
from urllib.parse import quote_plus #nn ter erro na conexão com o banco de dados, caso tenha caracteres especiais na senha
import os
from pathlib import Path    
import pandas as pd
from dotenv import load_dotenv #carregar variáveis de ambiente do arquivo .env

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

env_path = Path(__file__).parent.parent/'config'/'.env'
load_dotenv(env_path)
if not env_path.exists():
    logging.error(f"Arquivo .env não encontrado em: {env_path}")
    exit(1)

user = os.getenv('user')
password = os.getenv('password')
database = os.getenv('database')
host= os.getenv('host', 'host.docker.internal') #serve para acessar o banco de dados do host a partir do container Docker, Se fose deixar apenas local, seria "localhost"
def get_engine():
    logging.info(f"-> Criando engine de conexão com o banco de dados em {host}:5432/{database}...")
    return create_engine(
        f"postgresql+psycopg2://{user}:{quote_plus(password)}@{host}:5432/{database}",
        connect_args={"options": "-c lc_messages=C"}
    )

engine = get_engine()

def load_weather_data(table_name: str, df):
    df.to_sql(
        name=table_name, 
        con=engine, 
        if_exists='append', 
        index=False)

    logging.info(f"-> Dados da tabela {table_name} carregados com sucesso.")

    df_check = pd.read_sql_query(f"SELECT * FROM {table_name}", con=engine)
    logging.info(f"-> Verificação: {len(df_check)} linha(s) carregada(s) na tabela {table_name}.")  