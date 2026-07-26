import requests
import json 
from pathlib import Path 
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def extract_weather_data(url: str) -> dict:
    response = requests.get(url)
    
    # 1. Checa o status antes de tentar ler o JSON
    if response.status_code != 200:
        logging.error(f"Erro na requisição (Status Code: {response.status_code}): {response.text}")
        return {}
    
    data = response.json()

    if not data:
        logging.warning("Nenhum dado retornado da API")
        return {}

    # 2. Garante o caminho absoluto correto baseado no local deste script
    output_path = Path(__file__).resolve().parent.parent / 'data' / 'weather_data.json'
    output_dir = output_path.parent 
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(output_path, 'w', encoding='utf-8') as f: 
        json.dump(data, f, indent=4) 

    logging.info(f"Arquivo salvo com sucesso em {output_path}")
    return data