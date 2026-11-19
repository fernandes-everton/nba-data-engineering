# 01 — Planejamento Geral

## 1. Objetivo do projeto

Desenvolver um projeto completo de Engenharia de Dados utilizando informações da NBA como fonte de dados, com o objetivo de construir um pipeline capaz de coletar, armazenar, transformar e disponibilizar dados para análises.

O projeto será desenvolvido de maneira incremental, aplicando conceitos e ferramentas utilizados em ambientes profissionais de Engenharia de Dados.

Além da construção de um projeto para portfólio, o principal objetivo é compreender todas as etapas envolvidas no desenvolvimento e na implantação de um pipeline de dados.

## 2. Contexto e motivação

A NBA disponibiliza uma grande quantidade de informações relacionadas a partidas, jogadores, equipes e temporadas.

Esses dados permitem explorar diferentes aspectos do basquete, desde o desempenho individual dos atletas até o comportamento coletivo das equipes.

O projeto propõe utilizar essas informações para construir uma solução de dados que transforme dados originalmente disponibilizados pela fonte em informações organizadas e úteis para análises.

A biblioteca Python `nba_api` foi definida como ponto de partida para acessar os dados disponibilizados pela NBA.

## 3. Objetivos

O projeto possui dois objetivos principais:

### 3.1. Objetivo técnico

Construir um pipeline de Engenharia de Dados que contemple:

- Coleta de dados por meio de APIs.
- Armazenamento dos dados originais.
- Organização e transformação dos dados.
- Aplicação de regras de qualidade.
- Modelagem de dados para consultas analíticas.
- Disponibilização dos dados para ferramentas de Business Intelligence.

### 3.2. Objetivo de aprendizado

Desenvolver conhecimento prático sobre o ciclo completo de Engenharia de Dados, incluindo:

- Planejamento e definição de escopo.
- Arquitetura de dados.
- Exploração de fontes.
- Ingestão de dados.
- Processamento e transformação.
- Modelagem dimensional.
- Armazenamento e consulta.
- Orquestração e automação.
- Visualização e análise.
- Implantação e documentação.

## 4. Perguntas analíticas

O projeto deverá permitir investigar questões relacionadas ao desempenho individual e coletivo na NBA.

Entre as perguntas inicialmente identificadas estão:

1. Qual é o impacto real de um jogador no desempenho de sua equipe?
2. Como o desempenho de um jogador evolui ao longo das temporadas?
3. Quais fatores estatísticos estão relacionados às vitórias das equipes?
4. Quais padrões de arremesso são mais eficientes para determinados jogadores e equipes?
5. Como o comportamento dos jogadores muda em situações decisivas, especialmente nos momentos finais das partidas (*clutch time*)?

Essas perguntas servirão como referência para definir os dados necessários e orientar a modelagem analítica.

## 5. Direcionamento tecnológico

A solução será construída utilizando ferramentas práticas e acessíveis, priorizando tecnologias que permitam aplicar conceitos relevantes para o mercado de Engenharia de Dados.

Tecnologias e ferramentas consideradas no projeto:

- Python: linguagem principal para desenvolvimento.
- `nba_api`: acesso aos dados da NBA.
- Pandas: manipulação e análise de dados durante o desenvolvimento.
- PostgreSQL: banco de dados relacional.
- Docker: suporte à execução de serviços e ambientes.
- Git e GitHub: versionamento e organização do código.
- Apache Airflow: possibilidade de orquestração dos processos.
- Ferramentas de BI: disponibilização de análises e indicadores.

A utilização de cada ferramenta será definida conforme a necessidade de cada etapa, evitando introduzir complexidade antes de ela ser necessária.

## 6. Diretrizes de desenvolvimento

O desenvolvimento deverá seguir alguns princípios:

- Construção incremental, começando por um MVP.
- Organização do código e separação de responsabilidades.
- Versionamento desde o início.
- Documentação das decisões técnicas.
- Validação dos dados antes de avançar entre etapas.
- Utilização de ferramentas e práticas próximas às adotadas profissionalmente.
- Priorização do aprendizado e da compreensão do processo completo.

## 7. Escopo geral

O objetivo final é desenvolver uma solução que percorra o fluxo completo dos dados:

**Fonte de dados → Ingestão → Armazenamento → Transformação → Modelagem → Análise → BI**

A implementação será dividida em etapas, permitindo validar cada parte antes de avançar para a seguinte.

## 8. Resultado esperado

Ao final do projeto, espera-se possuir:

- Um pipeline funcional de Engenharia de Dados.
- Dados da NBA coletados e organizados.
- Processos de transformação e validação.
- Um modelo analítico estruturado.
- Dados disponíveis para consultas e visualizações.
- Documentação técnica do projeto.
- Um repositório público organizado e adequado para apresentação em portfólio.

**Status:** Etapa concluída.