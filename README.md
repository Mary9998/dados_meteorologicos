# 🌦️ Pipeline de Dados Meteorológicos

Pipeline ETL que coleta dados de clima da API do OpenWeather de hora em hora, trata as informações com pandas e acumula o histórico em um banco PostgreSQL. A orquestração é feita com Apache Airflow, em Docker.

## Objetivo

Uma consulta à API mostra apenas o momento atual. Ao guardar os dados a cada execução, o projeto cria um histórico que permite analisar tendências e alimentar dashboards.

## Demonstração

<table>
  <tr>
    <td align="center" width="50%">
      <img width="100%" height="961" alt="Captura de tela 2026-12-25 214902" src="https://github.com/user-attachments/assets/7089e04e-3e59-48cf-9304-9d487842b35a" />
      <br><sub>Execução no Airflow</sub>
    </td>
    <td align="center" width="50%">
      <img width="100%" height="953" alt="Captura de tela 2026-12-25 215056" src="https://github.com/user-attachments/assets/f3520112-486b-44c9-8bc7-676229f4f8b5" />

      <br><sub>Dados no PostgreSQL</sub>
    </td>
  </tr>
</table>

## Arquitetura


```mermaid
flowchart LR
    A[API OpenWeather] -->|Extract| B[JSON]
    B -->|Transform| C[Parquet temporário]
    C -->|Load| D[(PostgreSQL)]
```

| Etapa | Arquivo | O que faz |
|---|---|---|
| Extract | `src/extract_data.py` | Consulta a API e salva a resposta em `data/weather_data.json` |
| Transform | `src/transform_data.py` | Achata o JSON, renomeia colunas e converte datas para o fuso da Bahia |
| Load | `src/load_data.py` | Acrescenta os dados à tabela `ba_weather` |
| Orquestração | `dags/weather_dag.py` | Executa as etapas em sequência, de hora em hora |

## Tecnologias

Python, pandas, SQLAlchemy, PostgreSQL, Apache Airflow 3.1.7 e Docker Compose.

## Como executar

### Pré-requisitos

- Docker e Docker Compose (pelo menos 4 GB de memória para o Docker)
- PostgreSQL rodando na sua máquina, na porta 5432, com um banco criado para o projeto
- Chave de API do [OpenWeather](https://openweathermap.org/api)

### 1. Clone o repositório

```bash
git clone https://github.com/Mary9998/dados_meteorologicos.git
cd dados_meteorologicos
```

### 2. Crie os arquivos de ambiente

Na raiz do projeto, crie o arquivo `.env`:

```env
AIRFLOW_UID=50000
```

Depois crie o arquivo `config/.env`:

```env
API_KEY=sua_chave_do_openweather
user=seu_usuario_do_banco
password=sua_senha_do_banco
database=nome_do_banco
host=host.docker.internal
```

Esses arquivos contêm dados sensíveis e não devem ser enviados ao GitHub.

> No Linux, o endereço `host.docker.internal` exige a configuração `extra_hosts: ["host.docker.internal:host-gateway"]` no `docker-compose.yaml`.

### 3. Suba os contêineres

```bash
docker compose up -d
```

### 4. Ative o pipeline

Acesse http://localhost:8080 (usuário e senha padrão: `airflow`) e ative a DAG `youtube_weather_pipeline`.

As credenciais padrão servem apenas para desenvolvimento local.

### 5. Consulte os dados

```sql
SELECT datetime, city_name, temperature, humidity, weather_description
FROM ba_weather
ORDER BY datetime DESC;
```

## Limitações conhecidas

- A consulta `Bahia,BR` retorna um único ponto de referência do estado, não o clima de cada cidade.
- Ainda não há proteção contra registros duplicados.
- Se a API falhar, a etapa de extração não interrompe o pipeline, e o último JSON salvo pode ser carregado novamente.

## Próximos passos

- [ ] Fazer a tarefa de extração falhar quando a API retornar erro
- [ ] Impedir duplicatas por cidade e horário
- [ ] Adicionar testes automatizados
- [ ] Criar um dashboard com o histórico
