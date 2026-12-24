from sqlalchemy import create_engine, text  #biblioteca para conectar com o banco de dados, criar engine de conexão e executar comandos SQL
from urllib.parse import quote_plus #nn ter erro na conexão com o banco de dados, caso tenha caracteres especiais na senha
import os
from pathlib import Path    
import pandas as pd
from dotenv import load_dotenv #carregar variáveis de ambiente do arquivo .env

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

env_path = Path(__file__).parent.parent/'config'/'config.env'
load_dotenv(env_path)

user = os.getenv('user')
password = os.getenv('password')
database = os.getenv('database')
host = 'host.docker.internal' #serve para acessar o banco de dados do host a partir do container Docker, Se fose deixar apenas local, seria "localhost"
def create_engine():
    return create_engine(f"postgresql+psycopg2://{user}:{quote_plus(password)}@{host}:5432/{database}")