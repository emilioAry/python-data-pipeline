# Python Data Pipeline

Projeto desenvolvido para a disciplina Linguagem de Programação para Engenharia de Dados.

O objetivo é implementar um pipeline de dados modular utilizando Python, demonstrando conceitos de programação orientada a objetos, tratamento de exceções, decorators, logging e organização de pacotes.

## Objetivo

Construir um pipeline que execute três etapas:

1. **Extract:** download de um arquivo Parquet da fonte de dados.
2. **Transform:** padronização de colunas, conversão de tipos, remoção de duplicidades e criação de atributos derivados.
3. **Load:** gravação dos dados transformados em um arquivo Parquet.

## Fonte de dados

NYC Yellow Taxi Trip Records — agosto de 2026.

Fonte oficial: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page

Arquivo utilizado:

`yellow_tripdata_2026-08.parquet`

## Arquitetura

O projeto utiliza duas áreas de armazenamento:

- **Stage:** preserva o arquivo original de cada execução, identificado por um `run_id`.
- **Silver:** armazena os dados transformados. O arquivo é substituído após uma carga bem-sucedida.

Fluxo:

`Fonte Parquet → Extract → Stage → Transform → Load → Silver`

## Estrutura do projeto

```text
python-data-pipeline/
├── src/
│   └── data_pipeline/
│       ├── core/
│       ├── sources/
│       ├── tasks/
│       ├── utils/
│       └── main.py
├── data/
│   ├── stage/
│   └── silver/
├── logs/
├── tests/
├── pyproject.toml
├── .gitignore
└── README.md
```

## Tecnologias

- Python
- Pandas
- PyArrow
- Requests
- Pytest

## Pré-requisitos

- Python 3.10 ou superior
- Git

## Instalação

Clone o repositório:

```bash
git clone https://github.com/emilioAry/python-data-pipeline.git
cd python-data-pipeline
```

Crie e ative o ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

Instale o projeto e as dependências de desenvolvimento:

```bash
pip install -e ".[dev]"
```

## Execução

Execute o pipeline a partir da raiz do projeto:

```bash
python -m data_pipeline.main
```

Cada execução gera um identificador único (`run_id`).

Os arquivos originais são armazenados em `data/stage`, organizados por dataset e execução. Os dados transformados são gravados em `data/silver`.

## Logging

O pipeline registra informações de execução no console e em arquivos na pasta `logs`.

São registrados o início e o término do pipeline, o início e a conclusão das tarefas, eventuais falhas e o tempo de execução de cada tarefa.

## Testes

Execute os testes automatizados com:

```bash
pytest -v
```

Os testes verificam a execução sequencial do pipeline, o comportamento da tarefa de extração e as transformações dos dados.

## Licença

Projeto desenvolvido para fins acadêmicos.
```