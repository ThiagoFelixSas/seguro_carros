import pandas as pd

# Link para arquivos públicos:
url = "https://raw.githubusercontent.com/ThiagoFelixSas/seguro_carros/main/table_SEGUROS_1_Q1.csv"

try:
    df = pd.read_csv(url)
    print("Base carregada com sucesso!")
    print(df.head())
except Exception as e:
    print(f"Erro ao carregar: {e}")
