"""
Etapa 1 — Coleta de Dados

Google Trends + GitHub

bibliotecas

-requests
-pandas
-numpy
-seaborn
"""
# coleta_dados.py

from pytrends.request import TrendReq
from config import TECNOLOGIAS
import pandas as pd
import numpy as np
import time


def coletar_dados():

    pytrends = TrendReq(hl='en-US', tz=360)

    resultados = []

    for tech in TECNOLOGIAS:

        tentativas = 3

        for tentativa in range(tentativas):

            try:

                pytrends.build_payload([tech], timeframe='today 12-m')

                dados = pytrends.interest_over_time()

                if not dados.empty:

                    media = dados[tech].mean()
                    crescimento = dados[tech].iloc[-1] - dados[tech].iloc[0]
                    variacao = np.std(dados[tech])

                    resultados.append({
                        "tecnologia": tech,
                        "popularidade": media,
                        "crescimento": crescimento,
                        "variacao": variacao
                    })

                break

            except Exception as e:

                print(f"Tentativa {tentativa+1} erro com {tech}")

                time.sleep(15)

    return resultados