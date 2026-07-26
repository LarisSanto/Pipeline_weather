from sqlalchemy import create_engine
from urllib.parse import quote_plus 
import pandas as pd
import os
from pathlib import Path
from dotenv import load_dotenv
import logging 

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

env_path = Path(__file__).resolve().parent.parent / 'config' / '.env'
load_dotenv(env_path)

# Suporta tanto 'user'/'password' quanto 'POSTGRES_USER'/'POSTGRES_PASSWORD' com fallback
user = os.getenv('POSTGRES_USER') or os.getenv('user') or 'melissa'
password = os.getenv('POSTGRES_PASSWORD') or os.getenv('password') or '123'
database = os.getenv('POSTGRES_DB') or os.getenv('database') or 'youtube_weather_data'
host = os.getenv('POSTGRES_HOST') or 'postgres'

def get_engine():
    return create_engine(
        f"postgresql+psycopg2://{user}:{quote_plus(password)}@{host}:5432/{database}"
    )

def load_weather_data(table_name: str, df: pd.DataFrame):
    if df.empty:
        logging.warning("DataFrame vazio! Nenhum dado será inserido no banco.")
        return

    engine = get_engine()
    
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists='append',
        index=False
    )
    
    logging.info(f"✓ Dados carregados com sucesso na tabela '{table_name}'!")

    df_check = pd.read_sql(f'SELECT COUNT(*) FROM {table_name}', con=engine)
    logging.info(f"✓ Total de registros na tabela: {df_check.iloc[0, 0]}\n")