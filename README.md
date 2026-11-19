# NBA Data Engineering

Projeto de estudo e portfólio para praticar engenharia de dados com informações da NBA. O objetivo é construir um pipeline reproduzível para coletar, organizar e preparar dados para análise.

## Estrutura do projeto

- **data/**
  - **raw/**: dados como obtidos da fonte.
  - **trusted/**: dados validados e organizados.
  - **refined/**: dados preparados para análise.
- **src/**
  - **api/**: integrações e testes relacionados à API.
  - **ingestion/**: extração e ingestão de dados.
  - **transformations/**: limpeza e transformação de dados.
  - **utils/**: funções auxiliares.
- **tests/**: testes automatizados.
- **main.py**: ponto de entrada planejado, ainda vazio.
- **requirements.txt**: dependências Python.
- **README.md**: documentação e instruções de uso.

As pastas **data/**, **src/** e **tests/** representam a organização planejada. As etapas do pipeline ainda serão implementadas.

## Tecnologias

- **Python** — linguagem do projeto.
- **nba_api** — acesso a dados e endpoints relacionados à NBA.
- **pandas** e **NumPy** — análise e processamento de dados.
- **requests** — requisições HTTP.

As dependências estão listadas em [requirements.txt](requirements.txt).

## Instalação

Crie o ambiente virtual na raiz do projeto. No Linux, use:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Com o ambiente ativado, instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Executar o teste inicial

O teste existente consulta os dados estáticos de jogadores fornecidos por **nba_api** e imprime a quantidade encontrada e uma amostra dos cinco primeiros. Execute-o com: python src/api/test_connection.py.

## Camadas de dados planejadas

- **data/raw/**: cópia dos dados como recebidos da fonte.
- **data/trusted/**: dados validados e organizados.
- **data/refined/**: dados preparados para análise.

O formato de armazenamento e as tecnologias adicionais serão definidos conforme os requisitos do projeto evoluírem.
