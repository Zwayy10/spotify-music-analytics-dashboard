# Wavecount — Spotify Music Analytics Dashboard

Dashboard analítico de portfólio que simula um cenário real de **Business Intelligence** para uma plataforma de streaming de música: tratamento de dados, modelagem de KPIs, consultas SQL, análise exploratória em Python e visualização interativa com foco em geração de insights de negócio.

## 🎯 Qual problema o projeto resolve

Simula a rotina de um(a) Analista de Dados de uma plataforma de streaming que precisa responder, de forma recorrente, perguntas como: quais artistas e músicas geram mais valor, como o consumo evolui ao longo do tempo, quais gêneros performam melhor e o que realmente está associado ao sucesso de uma faixa — transformando uma base bruta e com problemas de qualidade em um dashboard confiável para tomada de decisão.

## 🧰 Ferramentas utilizadas

- **Python (Pandas, NumPy)** — geração/tratamento de dados e cálculo de métricas
- **SQLite/SQL** — consultas analíticas (`queries.sql`)
- **HTML, CSS e Chart.js** — dashboard interativo, com filtros dinâmicos client-side
- **Git/GitHub** — versionamento e publicação do portfólio

## 📁 Estrutura dos arquivos entregues

| Arquivo | Conteúdo |
|---|---|
| `spotify_raw_dirty.csv` | Dataset bruto, com problemas de qualidade propositais |
| `spotify_clean.csv` | Dataset tratado, pronto para análise |
| `data_dictionary.md` | Dicionário de dados de `spotify_clean.csv` |
| `analysis.py` | Pipeline completo: limpeza dos dados + cálculo de KPIs e insights |
| `queries.sql` | Consultas SQL usadas para responder às perguntas de negócio |
| `spotify_music_analytics_dashboard.html` | Dashboard interativo (abrir no navegador) |
| `README.md` | Este documento |

## 🧹 Tratamento de dados

A base bruta foi construída com problemas comuns em cenários reais, todos identificados e tratados (processo completo comentado em `analysis.py`):

- **Nomes de artista inconsistentes** (espaços extras, caixa alta/baixa) → padronizados com `.strip().title()`
- **Nomenclatura de gênero divergente** ("hip hop", "RnB", "mpb") → mapeados para um padrão único
- **8 linhas duplicadas** → removidas mantendo a primeira ocorrência
- **Datas em formatos diferentes** (`YYYY-MM-DD` e `DD/MM/YYYY`) → normalizadas
- **Duração registrada em segundos por engano** em algumas linhas → corrigida para milissegundos
- **Streams negativos** (erro de sistema) → tratados como nulo
- **23 valores nulos** em streams, popularidade e duração → imputados pela mediana do gênero
- **Outliers extremos de duração** → tratados via winsorization (percentis 1%/99%)

Resultado: de 302 linhas brutas para **294 linhas tratadas e confiáveis**.

## 📊 KPIs e visualizações

O dashboard segue a estrutura de storytelling **Visão Geral → Tendências → Artistas → Músicas → Insights**, com filtros interativos (ano, artista, álbum, gênero e popularidade mínima) que atualizam todos os gráficos em tempo real.

## 💡 Principais insights encontrados

1. **Concentração de mercado**: os 10% de artistas com melhor desempenho (5 de 50) respondem por **49,2%** de todos os streams — um padrão de cauda longa consistente com o mercado real de streaming.
2. **Popularidade não é sinônimo de streams**: a correlação entre as duas métricas é positiva, porém moderada (**r ≈ 0,32**) — há exceções relevantes.
3. **Reggaeton lidera em volume, mas Pop tem a popularidade média mais consistente**; Hip-Hop tem o maior número de faixas, porém a menor popularidade média — um gênero de cauda longa dentro da própria base.
4. **Características de áudio (energy, danceability, valence) têm correlação praticamente nula com popularidade** (r entre -0,01 e -0,08) — sucesso comercial não é bem explicado só por atributos sonoros.
5. **Duração média de 3min 28s**, alinhada à tendência do mercado por faixas mais curtas.
6. **2021 foi o ano de pico de streams**, puxado por poucos lançamentos de alto desempenho — reforçando o padrão de concentração também ao longo do tempo.

## 🚧 Principais desafios

- Simular estatisticamente um comportamento de cauda longa realista (poucos artistas concentrando a maior parte dos streams) sem um dataset real disponível no ambiente.
- Projetar problemas de qualidade de dados plausíveis (não aleatórios demais) para que a etapa de tratamento fizesse sentido analítico.
- Construir filtros interativos que recalculam KPIs e 7 visualizações diferentes em tempo real, mantendo performance e consistência entre os gráficos.

## 🧠 Competências de Data Analytics demonstradas

`Tratamento e limpeza de dados` · `Modelagem de KPIs` · `SQL` · `Python (Pandas/NumPy)` · `Data Visualization` · `Data Storytelling` · `Pensamento analítico` · `Geração de insights de negócio` · `Design de dashboard`

---
*Projeto desenvolvido para portfólio de Data Analyst / BI — pronto para ser publicado no LinkedIn e GitHub.*
