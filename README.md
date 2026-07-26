<!-- Capa animada superior -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=2F2F2F&height=120&section=header" alt="Capa animada superior" width="1000" />
</p> 



# Pipeline ETL - Dados Meteorológicos de São Paulo.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Apache Airflow](https://img.shields.io/badge/Apache%20Airflow-017CEE?style=for-the-badge&logo=Apache%20Airflow&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

<br>

Este projeto consiste em uma pipeline automatizada de engenharia de dados (ETL) desenvolvida para extrair, transformar e carregar dados meteorológicos em tempo real da cidade de São Paulo.
O objetivo principal é orquestrar o fluxo contínuo de dados de forma automatizada, garantindo que as métricas de clima sejam tratadas e armazenadas adequadamente para análises futuras.

<br>

### Tecnologias Utilizadas.

- Linguagem: Python 3.12;
- Orquestração de Pipelines: Apache Airflow;
- Containerização: Docker & Docker Compose;
- Banco de Dados: PostgreSQL;
- Manipulação e Trata de Dados: Pandas, SQLAlchemy, JSON;
- Ambiente de Desenvolvimento: GitHub Codespaces / VS Code.

<br>

### Arquitetura e Fluxo do Pipeline (ETL).

A pipeline segue uma estrutura modular para garantir a legibilidade e manutenção do código, dividida nas seguintes etapas:

1. Extração (`src/extract_data.py`):
- Realiza chamadas para a API de clima e obtém os dados brutos de São Paulo em formato JSON.

2. Transformação (`src/transform_data.py`):
- Processa e limpa os dados brutos; 
- Converte o JSON em um DataFrame do Pandas e estrutura apenas as colunas necessárias (temperatura, coordenadas, timestamp, etc.).

3. Carga (`src/load_data.py`):
- Estabelece conexão com o banco de dados PostgreSQL;
- Insere os novos dados na tabela `sp_weather` sem sobrescrever o histórico (`append`).

5. Orquestração (`dags/weather_dag.py`):
- Define a DAG do Apache Airflow que conecta todas as funções acima e agenda a execução automática.

<br>

### Demonstração do Projeto

<br>

 Orquestração no Apache Airflow | A pipeline é executada de forma automatizada pelo Airflow, gerenciando as tarefas de extração, transformação e carga dos dados.

<img width="1920" height="1060" alt="Captura de tela 2026-07-26 154404" src="https://github.com/user-attachments/assets/0b8d486c-2765-4ad1-8f87-6facd378fd80" />

<br>
<br>


Dados Armazenados no PostgreSQL | Após a execução da DAG, os dados de clima de São Paulo são transformados e gravados na tabela `sp_weather`.

<img width="1920" height="1060" alt="Captura de tela 2026-07-26 153817" src="https://github.com/user-attachments/assets/eff178f7-a067-43a3-96fc-d4853b496f2e" />



### Créditos e Referências
Projeto desenvolvido como estudo prático com base no tutorial/conteúdo da **vbluuiza**, com o objetivo de aplicar na prática conceitos de engenharia de dados, orquestração de pipelines com Apache Airflow e conteinerização com Docker.



<br>
<br>

<!-- Capa animada inferior -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=2F2F2F&height=120&section=footer" alt="Capa animada inferior" width="1000" />
</p>
