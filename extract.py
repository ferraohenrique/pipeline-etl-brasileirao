import pandas as pd

def extract(caminho="data/raw/campeonato-brasileiro-gols.csv"):
    df = pd.read_csv(caminho)
    print(f"Extraídas {len(df)} linhas")
    return df