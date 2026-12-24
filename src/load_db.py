from sqlalchemy import create_engine, text  #biblioteca para conectar com o banco de dados, criar engine de conexão e executar comandos SQL
from urllib.parse import quote_plus #nn ter erro na conexão com o banco de dados, caso tenha caracteres especiais na senha
import os
from pathlib import Path    
import pandas as pd
from dotenv import load_dotenv #carregar variáveis de ambiente do arquivo .env

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')