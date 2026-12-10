import sqlite3

def load(df, banco="data/processed/brasileirao.db"):
    con = sqlite3.connect(banco)
    df.astype(object).to_sql("gols", con, if_exists="replace", index=False)
    con.close()
    print("Dados carregados na tabela 'gols'")