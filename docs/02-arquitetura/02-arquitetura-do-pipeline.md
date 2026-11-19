# 02 — Arquitetura do Pipeline

## 1. Objetivo

Definir a arquitetura inicial da solução de Engenharia de Dados da NBA, estabelecendo como os dados serão coletados, armazenados, transformados e disponibilizados para análise.

A arquitetura foi pensada para permitir a evolução gradual do projeto, começando por uma estrutura simples e adicionando componentes conforme as necessidades forem surgindo.

## 2. Visão geral da arquitetura

A solução foi planejada considerando três componentes principais:

1. Data Lake.
2. Data Warehouse.
3. Business Intelligence (BI).

O fluxo geral previsto é:

**NBA API → Ingestão → Data Lake → Transformação → Data Warehouse → BI**

## 3. Componentes da arquitetura

### 3.1. Fonte de dados

A fonte inicial será a NBA, acessada por meio da biblioteca Python `nba_api`.

Os dados serão obtidos por meio dos endpoints disponibilizados pela API, conforme as necessidades do projeto.

### 3.2. Data Lake

O Data Lake será responsável por armazenar os dados coletados da fonte.

Sua função é preservar os dados de origem e permitir que eles sejam utilizados posteriormente nos processos de transformação.

A organização em camadas será desenvolvida gradualmente.

A abordagem Bronze, Silver e Gold foi considerada como referência para a evolução dessa organização:

- **Bronze:** dados originais, preservados conforme recebidos.
- **Silver:** dados tratados, padronizados e validados.
- **Gold:** dados organizados para utilização analítica.

A implementação dessas camadas será detalhada nas etapas de ingestão e transformação.

### 3.3. Data Warehouse

O Data Warehouse será responsável por disponibilizar dados estruturados e organizados para consultas analíticas.

Nele serão aplicados conceitos de modelagem dimensional, permitindo relacionar informações de jogadores, equipes, partidas e temporadas.

O modelo será desenvolvido considerando as perguntas analíticas e o MVP definido posteriormente.

### 3.4. Business Intelligence

A camada de BI será responsável por apresentar os dados transformados em indicadores, gráficos e painéis.

O objetivo será permitir a exploração das informações e responder às perguntas analíticas estabelecidas no planejamento.

A ferramenta de BI e sua implementação serão definidas em uma etapa posterior.

## 4. Fluxo de dados

O fluxo conceitual definido para a solução é:

1. Acessar a fonte de dados da NBA.
2. Coletar os dados necessários.
3. Armazenar os dados originais no Data Lake.
4. Aplicar processos de limpeza, padronização e validação.
5. Organizar os dados em estruturas adequadas para análise.
6. Disponibilizar os dados no Data Warehouse.
7. Construir análises e visualizações na camada de BI.

## 5. Organização técnica do projeto

A implementação deverá manter separadas as responsabilidades de acesso à API, ingestão, transformação e funções auxiliares.

Uma estrutura de código considerada para orientar essa organização foi:

```text
src/
├── api/
├── ingestion/
├── transformations/
└── utils/
```

Também foi considerada uma organização dos dados por estágio de processamento:

```text
data/
├── raw/
├── trusted/
└── refined/
```

Essas estruturas representam uma proposta inicial de organização técnica. A estrutura definitiva será ajustada conforme a implementação evoluir.

## 6. Ferramentas e tecnologias

As ferramentas consideradas para a arquitetura incluem:

| Tecnologia | Responsabilidade |
|---|---|
| Python | Desenvolvimento dos processos |
| nba_api | Acesso à fonte de dados |
| Pandas | Manipulação de dados |
| PostgreSQL | Armazenamento relacional e suporte ao DW |
| Docker | Ambiente de execução de serviços |
| Git/GitHub | Versionamento |
| Apache Airflow | Orquestração dos processos |
| Ferramenta de BI | Visualização e análise |

A adoção de cada componente será feita de acordo com a necessidade da etapa correspondente.

## 7. Princípios arquiteturais

A arquitetura deverá seguir os seguintes princípios:

- Separação entre ingestão, armazenamento e transformação.
- Preservação dos dados originais.
- Organização dos dados em etapas de processamento.
- Possibilidade de reprocessamento.
- Facilidade de manutenção e evolução.
- Separação entre os dados operacionais e as estruturas analíticas.
- Desenvolvimento incremental.

## 8. Evolução da arquitetura

A arquitetura definida representa uma primeira versão, adequada ao escopo inicial do projeto.

Não se pretende implementar todos os componentes e níveis de complexidade imediatamente.

A evolução ocorrerá conforme os processos forem construídos e validados.

## 9. Resultado esperado

A arquitetura deverá sustentar um pipeline completo, desde a coleta dos dados da NBA até sua disponibilização para análises e visualizações.

**Status:** Etapa concluída em sua definição inicial. A implementação dos componentes será realizada nas etapas seguintes.