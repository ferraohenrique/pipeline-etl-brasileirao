from extract import extract
from transform import transform
from load import load

df = extract("data/raw/campeonato-brasileiro-gols.csv")
df = transform(df)
load(df)