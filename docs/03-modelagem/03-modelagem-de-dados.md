# 03 — Modelagem de Dados

## 1. Objetivo

Definir a estrutura inicial do modelo analítico do projeto, considerando o MVP estabelecido na etapa anterior.

A modelagem deverá organizar as informações coletadas de maneira que possam ser consultadas e utilizadas para responder às perguntas analíticas do projeto.

## 2. Abordagem

O modelo foi direcionado à organização analítica dos dados, utilizando uma tabela de fatos principal e entidades relacionadas.

A estrutura deverá permitir consultas sobre o desempenho dos jogadores por partida e possibilitar agregações por jogador, equipe e temporada.

## 3. Granularidade

A granularidade definida para a tabela de fatos é:

**Uma linha por jogador em cada partida.**

Essa definição é fundamental porque determina o significado de cada registro e orienta a seleção dos identificadores e métricas.

## 4. Tabela de fatos

### `fct_player_game_stats`

A tabela armazenará as estatísticas individuais dos jogadores em cada partida.

**Métricas previstas:**

- `pts`
- `reb`
- `ast`
- `stl`
- `blk`
- `tov`
- `min`
- `fgm`
- `fga`
- `fg3m`
- `fg3a`
- `ftm`
- `fta`

**Identificadores necessários:**

- Identificador do jogador.
- Identificador da equipe.
- Identificador da partida.
- Referência à temporada.

A estrutura física definitiva, incluindo tipos de dados, nomes de colunas e restrições, será consolidada durante a implementação.

## 5. Entidades e dimensões

As entidades identificadas para o modelo inicial são:

### `players`

Representa os jogadores da NBA.

Deverá permitir identificar o atleta associado a cada registro da tabela de fatos.

### `teams`

Representa as equipes da NBA.

Deverá permitir analisar o desempenho dos jogadores considerando a equipe associada à partida.

### `games`

Representa as partidas disputadas.

Deverá permitir contextualizar as estatísticas individuais com informações sobre os jogos.

### `seasons`

Representa as temporadas da NBA.

Deverá permitir agrupar e comparar o desempenho dos jogadores ao longo do tempo.

## 6. Relacionamentos conceituais

A estrutura conceitual considera que:

- Um jogador pode possuir vários registros na tabela de fatos.
- Uma equipe pode estar associada a vários registros da tabela de fatos.
- Uma partida pode possuir vários registros de jogadores na tabela de fatos.
- Uma temporada pode estar relacionada a várias partidas.

A tabela `fct_player_game_stats` será o ponto central das consultas analíticas.

## 7. Identificadores

Os identificadores necessários para relacionar os dados deverão ser obtidos da fonte de dados e preservados durante o processo de ingestão.

Na exploração da API, os seguintes campos foram identificados como relevantes:

| Entidade | Campo identificado na API |
|---|---|
| Jogador | `personId` |
| Equipe | `teamId` |
| Partida | `gameId` |

A combinação `gameId + personId` será considerada candidata à identificação única dos registros da tabela de fatos.

Sua unicidade deverá ser validada em uma amostra mais ampla antes da implementação definitiva das restrições do modelo.

## 8. Métricas e padronização

Os nomes definidos para as métricas do modelo são nomes padronizados para a camada analítica.

Os campos originais da API poderão possuir nomenclaturas diferentes.

A conversão entre os nomes da fonte e os nomes do modelo deverá ocorrer durante o processo de transformação, preservando os dados originais na camada de origem.

## 9. Relação com a arquitetura

A modelagem analítica será utilizada na construção do Data Warehouse.

Os dados deverão passar pelos processos de ingestão e transformação antes de serem disponibilizados no modelo analítico.

A separação entre dados originais, dados tratados e estruturas analíticas deverá ser mantida conforme a arquitetura definida para o projeto.

## 10. Pontos a detalhar na implementação

A definição conceitual do modelo não encerra todas as decisões necessárias para sua implementação.

Ainda deverão ser detalhados:

- Tipos de dados das colunas.
- Chaves primárias e estrangeiras.
- Restrições de integridade.
- Estratégia de atualização dos registros.
- Tratamento de dados ausentes.
- Histórico de alterações das dimensões.
- Estrutura física das tabelas.
- Regras de qualidade dos dados.

Essas definições deverão ser realizadas conforme a exploração da fonte e a implementação dos processos de ingestão e transformação.

## 11. Resultado esperado

O modelo deverá permitir armazenar e consultar estatísticas individuais por partida, oferecendo uma estrutura consistente para análises por jogador, equipe e temporada.

**Status:** Modelagem conceitual inicial definida. Detalhamento físico e validações adicionais permanecem para as etapas de implementação.