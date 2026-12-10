import pandas as pd

def transform(df):
    # 1. Corrigir nome da coluna e padronizar texto
    df = df.rename(columns={"rodata": "rodada"})
    for col in ["clube", "atleta", "minuto", "tipo_de_gol"]:
        df[col] = df[col].astype("string").str.strip()

    # 2. Tipo de gol vazio = gol normal
    df["tipo_de_gol"] = df["tipo_de_gol"].fillna("Normal")
    df["tipo_de_gol"] = df["tipo_de_gol"].replace(
        {"Penalty": "Pênalti", "Gol Contra": "Gol contra"}
    )

    # 3. Separar minuto base e acréscimo (ex.: "45+2" -> 45 e 2)
    partes = df["minuto"].str.extract(r"^\s*(\d+)\s*(?:\+\s*(\d+))?")
    df["minuto_base"] = pd.to_numeric(partes[0], errors="coerce").astype("Int64")
    df["acrescimo"] = pd.to_numeric(partes[1], errors="coerce").fillna(0).astype(int)

    # 4. Criar colunas novas: tempo e faixa de minuto
    df["tempo"] = df["minuto_base"].apply(
        lambda m: None if pd.isna(m) else ("1º tempo" if m <= 45 else "2º tempo")
    )
    faixas = pd.cut(
        df["minuto_base"].astype(float),
        bins=[-1, 15, 30, 45, 60, 75, 1000],
        labels=["0-15", "16-30", "31-45", "46-60", "61-75", "76-90+"],
    )
    df["faixa_minuto"] = faixas.astype("object")

    # 5. Relatório rápido
    print(f"Após transformação: {len(df)} linhas")
    print("Minutos que não viraram número:", df["minuto_base"].isna().sum())
    print(df["tipo_de_gol"].value_counts())

    return df