# main.py

from coleta import coletar_dados
from analise import analisar_dados
from graficos import plotar_graficos

def main():

    dados = coletar_dados()

    df = analisar_dados(dados)

    print(df)

    plotar_graficos(df)

if __name__ == "__main__":
    main()