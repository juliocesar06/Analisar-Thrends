import pandas as pd

def analisar_dados(dados):

    df = pd.DataFrame(dados)

    # Normalização
    df["popularidade_norm"] = df["popularidade"] / df["popularidade"].max()
    df["crescimento_norm"] = (df["crescimento"] - df["crescimento"].min()) / (df["crescimento"].max() - df["crescimento"].min())
    df["variacao_norm"] = df["variacao"] / df["variacao"].max()

    df["score"] = (
        df["popularidade"] * 0.4 +
        df["crescimento"] * 0.3 +
        df["variacao"] * 0.3
    )

    df = df.sort_values(by="score", ascending=False)

    return df