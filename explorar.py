import pandas as pd

df = pd.read_csv("data/raw/campeonato-brasileiro-gols.csv")

print("=== COLUNAS ===")
print(df.columns.tolist())

print("\n=== PRIMEIRAS LINHAS ===")
print(df.head())

print("\n=== TIPOS E TAMANHO ===")
print(df.info())

print("\n=== VALORES VAZIOS POR COLUNA ===")
print(df.isnull().sum())

print("\n=== LINHAS DUPLICADAS ===")
print(df.duplicated().sum())