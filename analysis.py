"""
Spotify Music Analytics Dashboard
----------------------------------
Pipeline de tratamento de dados e geração de métricas/insights.

Entrada:  spotify_raw_dirty.csv  (dataset bruto, com problemas de qualidade)
Saída:    spotify_clean.csv      (dataset tratado, usado no dashboard e nas queries SQL)

Requisitos: pandas, numpy
    pip install pandas numpy
"""

import pandas as pd
import numpy as np
from datetime import datetime

# =========================================================
# 1. CARGA DOS DADOS BRUTOS
# =========================================================
df = pd.read_csv("spotify_raw_dirty.csv")
print(f"Linhas brutas carregadas: {len(df)}")

# =========================================================
# 2. TRATAMENTO DOS DADOS
# =========================================================

# 2.1 Padronizar nomes de artistas (remover espaços extras e normalizar capitalização)
df["artist"] = df["artist"].astype(str).str.strip().str.title()

# 2.2 Padronizar nomenclatura de gêneros (variações como "hip hop", "RnB", "mpb")
genre_map = {
    "hip hop": "Hip-Hop", "Eletronica": "Eletrônica",
    "RnB": "R&B", "mpb": "MPB",
}
df["genre"] = df["genre"].astype(str).str.strip().replace(genre_map)

# 2.3 Remover duplicidades exatas (mesma faixa registrada mais de uma vez)
subset_cols = [c for c in df.columns if c != "track_id"]
dup_count = df.duplicated(subset=subset_cols).sum()
df = df.drop_duplicates(subset=subset_cols, keep="first")
print(f"Duplicidades removidas: {dup_count}")

# 2.4 Padronizar datas (algumas vieram em formato dd/mm/yyyy em vez de yyyy-mm-dd)
def parse_date(d):
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(str(d), fmt).date().isoformat()
        except Exception:
            continue
    return np.nan

df["release_date"] = pd.to_datetime(df["release_date"].apply(parse_date), errors="coerce")

# 2.5 Corrigir duração registrada em segundos por engano (valores anormalmente baixos)
mask_sec = df["duration_ms"] < 1000
df.loc[mask_sec, "duration_ms"] = df.loc[mask_sec, "duration_ms"] * 1000

# 2.6 Streams negativos (erro de sistema) -> tratar como nulo
df.loc[df["streams"] < 0, "streams"] = np.nan

# 2.7 Imputação de nulos pela mediana do gênero (streams, popularidade, duração)
df["genre"] = df["genre"].fillna("Não Informado")
for col in ["streams", "popularity", "duration_ms"]:
    df[col] = df.groupby("genre")[col].transform(lambda s: s.fillna(s.median()))

# 2.8 Tratar outliers extremos de duração via winsorization (percentis 1% / 99%)
low, high = df["duration_ms"].quantile([0.01, 0.99])
df["duration_ms"] = df["duration_ms"].clip(low, high)

# 2.9 Corrigir tipos de dados
df["streams"] = df["streams"].round().astype(int)
df["popularity"] = df["popularity"].round(1)
df["duration_ms"] = df["duration_ms"].round().astype(int)
df["track_id"] = df["track_id"].astype(int)

# 2.10 Métricas derivadas
df["duration_min"] = round(df["duration_ms"] / 60000, 2)
df["release_year"] = df["release_date"].dt.year

df = df.sort_values("track_id").reset_index(drop=True)
df.to_csv("spotify_clean.csv", index=False)
print(f"Linhas finais após tratamento: {len(df)}")

# =========================================================
# 3. KPIs PRINCIPAIS
# =========================================================
total_streams = df["streams"].sum()
total_tracks = len(df)
total_artists = df["artist"].nunique()
avg_popularity = df["popularity"].mean()
top_track = df.loc[df["streams"].idxmax()]
top_artist = df.groupby("artist")["streams"].sum().idxmax()

print("\n--- KPIs ---")
print(f"Total de streams: {total_streams:,}")
print(f"Total de músicas: {total_tracks}")
print(f"Total de artistas: {total_artists}")
print(f"Popularidade média: {avg_popularity:.1f}")
print(f"Música mais reproduzida: {top_track['track_name']} ({top_track['artist']})")
print(f"Artista líder em streams: {top_artist}")

# =========================================================
# 4. INSIGHTS ANALÍTICOS
# =========================================================

# 4.1 Concentração de streams entre os artistas top 10%
artist_totals = df.groupby("artist")["streams"].sum().sort_values(ascending=False)
n_top10pct = max(1, round(len(artist_totals) * 0.10))
share_top10pct = artist_totals.head(n_top10pct).sum() / artist_totals.sum() * 100
print(f"\nTop {n_top10pct} artistas (10%) concentram {share_top10pct:.1f}% dos streams")

# 4.2 Correlação popularidade x streams
corr_pop_streams = df["popularity"].corr(df["streams"])
print(f"Correlação popularidade x streams: {corr_pop_streams:.2f}")

# 4.3 Correlação de audio features com popularidade
for feat in ["energy", "danceability", "valence", "acousticness"]:
    print(f"Correlação {feat} x popularidade: {df[feat].corr(df['popularity']):.2f}")

# 4.4 Gênero com maior popularidade média vs. maior volume de streams
genre_pop = df.groupby("genre")["popularity"].mean().sort_values(ascending=False)
genre_streams = df.groupby("genre")["streams"].sum().sort_values(ascending=False)
print(f"\nGênero com maior popularidade média: {genre_pop.index[0]} ({genre_pop.iloc[0]:.1f})")
print(f"Gênero com maior volume de streams: {genre_streams.index[0]}")

# 4.5 Duração média das faixas
print(f"Duração média: {df['duration_min'].mean():.2f} min")

# 4.6 Ano de pico de streams
year_streams = df.groupby("release_year")["streams"].sum().sort_values(ascending=False)
print(f"Ano de pico de streams: {int(year_streams.index[0])}")
