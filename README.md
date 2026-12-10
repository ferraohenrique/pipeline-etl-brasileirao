# Pipeline ETL: Gols do Brasileirão

Pipeline em Python que extrai, limpa e transforma dados de **10.820 gols** do Campeonato Brasileiro (autor, clube, minuto e tipo de cada gol), carrega tudo em um banco SQLite e responde perguntas de análise com SQL.

## Fonte dos dados

Dataset do ValorFinal: [Dados abertos do Brasileirão 2026](https://valorfinal.com.br/brasileirao/dados-abertos#google_vignette)

## Tecnologias

Python 3 · pandas · SQLite · SQL · Git/GitHub

## O que o pipeline faz

1. **Extract** (`extract.py`): lê o CSV bruto com pandas.
2. **Transform** (`transform.py`):
   - corrige o nome da coluna `rodata` para `rodada`;
   - padroniza os textos (remove espaços extras);
   - preenche `tipo_de_gol` vazio com "Normal" e traduz os tipos para "Pênalti" e "Gol contra";
   - separa o minuto em `minuto_base` e `acrescimo` (ex.: `45+2`);
   - cria as colunas `tempo` (1º ou 2º tempo) e `faixa_minuto`.
3. **Load** (`load.py`): grava o resultado na tabela `gols` do banco `data/processed/brasileirao.db`.

## Estrutura do projeto

```
pipeline-etl-brasileirao/
├── data/
│   ├── raw/          # CSV original
│   └── processed/    # banco SQLite gerado
├── docs/             # prints dos resultados
├── sql/
│   └── consultas.sql
├── explorar.py       # exploração inicial dos dados
├── extract.py
├── transform.py
├── load.py
├── main.py
└── README.md
```

## Como rodar

1. Baixe o CSV do dataset e coloque em `data/raw/`.
2. Ajuste o nome do arquivo em `main.py`.
3. Instale a dependência e execute:

```
pip3 install pandas
python3 main.py
```

As consultas estão em `sql/consultas.sql` e podem ser executadas no DB Browser for SQLite.

## Principais resultados

### Artilheiros (sem gols contra)

| Jogador | Gols |
|---|---|
| Gabriel Barbosa | 107 |
| Pedro | 84 |
| Luciano da Rocha Neves | 84 |
| Fred | 81 |
| Diego Souza | 80 |

![Artilheiros](docs/artilheiros.png)

### Gols por clube

| Clube | Gols |
|---|---|
| Flamengo | 729 |
| Palmeiras | 707 |
| Atletico-MG | 648 |
| Sao Paulo | 570 |
| Corinthians | 566 |

![Gols por clube](docs/gols-por-clube.png)

### Gols por faixa de minuto

| Faixa | Gols |
|---|---|
| 0-15 | 1.327 |
| 16-30 | 1.458 |
| 31-45 | 2.011 |
| 46-60 | 1.703 |
| 61-75 | 1.774 |
| 76-90+ | 2.547 |

![Faixa de minuto](docs/faixa-minuto.png)

### Gols por tipo e por tempo

| Tipo | Gols |
|---|---|
| Normal | 9.527 |
| Pênalti | 1.025 |
| Gol contra | 268 |

| Tempo | Gols |
|---|---|
| 1º tempo | 4.796 |
| 2º tempo | 6.024 |

![Tipo de gol](docs/tipo-de-gol.png)
![Por tempo](docs/por-tempo.png)

### Observações

- O 2º tempo concentra cerca de 55,7% dos gols.
- A faixa 76-90+ é a que mais tem gols (cerca de 23,5% do total).
- Pênaltis representam cerca de 9,5% dos gols.

## Qualidade dos dados

- 0 linhas duplicadas e 0 minutos sem conversão para número.
- `tipo_de_gol` estava vazio em 9.527 linhas, tratado como gol normal.

**Limitações:** a base traz apenas gols (não tem partidas completas, então não dá para calcular resultados); os nomes dos clubes vêm sem acento, como na fonte; os gols contra entram na contagem por clube.

## O que aprendi

Estruturar um pipeline ETL em módulos, tratar dados com pandas, trabalhar com SQLite e escrever consultas SQL com `GROUP BY`, além de documentar o projeto e versioná-lo com Git.

## Autor

Henrique Ferrão · [LinkedIn](www.linkedin.com/in/henrique-ferrão-244237380) · [GitHub](https://github.com/ferraohenrique)