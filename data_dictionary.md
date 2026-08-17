# Dicionário de Dados — `spotify_clean.csv`

| Coluna | Tipo | Descrição |
|---|---|---|
| `track_id` | inteiro | Identificador único da faixa |
| `track_name` | texto | Nome da música |
| `artist` | texto | Nome do artista (padronizado) |
| `album` | texto | Nome do álbum |
| `release_date` | data (YYYY-MM-DD) | Data de lançamento |
| `release_year` | inteiro | Ano de lançamento (derivado de `release_date`) |
| `genre` | texto | Gênero musical (padronizado) |
| `streams` | inteiro | Número total de reproduções |
| `popularity` | decimal (0–100) | Score de popularidade da faixa |
| `duration_ms` | inteiro | Duração da faixa em milissegundos |
| `duration_min` | decimal | Duração da faixa em minutos (derivado de `duration_ms`) |
| `danceability` | decimal (0–1) | Quão dançante é a faixa |
| `energy` | decimal (0–1) | Intensidade e atividade percebida da faixa |
| `valence` | decimal (0–1) | Positividade musical transmitida (0 = triste/negativa, 1 = feliz/eufórica) |
| `acousticness` | decimal (0–1) | Probabilidade de a faixa ser acústica |
| `instrumentalness` | decimal (0–1) | Probabilidade de a faixa não conter vocais |
| `speechiness` | decimal (0–1) | Presença de palavras faladas na faixa |
| `tempo` | decimal (BPM) | Andamento estimado da faixa em batidas por minuto |

## Origem dos dados

O dataset é **sintético**, gerado proceduralmente em Python (`generate_raw.py`) para simular o comportamento estatístico real de uma base de streaming: distribuição de cauda longa entre artistas (poucos concentram a maioria dos streams), variação de popularidade por gênero e correlações realistas entre características de áudio. Essa abordagem foi necessária porque não havia acesso a um dataset público real no ambiente de execução — a estrutura de colunas segue o padrão de datasets públicos do Spotify (ex.: Kaggle "Spotify Tracks Dataset").

Antes da limpeza, foram injetados propositalmente problemas comuns de qualidade de dados (`spotify_raw_dirty.csv`): valores nulos, duplicidades, inconsistência de nomenclatura, datas em formatos diferentes e outliers — para permitir uma etapa de tratamento de dados realista, documentada em `analysis.py`.
