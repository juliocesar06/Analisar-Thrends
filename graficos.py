import matplotlib.pyplot as plt

def plotar_graficos(df):

    plt.figure(figsize=(15,5))

    # Popularidade
    plt.subplot(1,3,1)
    plt.bar(df["tecnologia"], df["popularidade"])
    plt.title("Popularidade")
    plt.xticks(rotation=45)

    # Crescimento
    plt.subplot(1,3,2)
    plt.bar(df["tecnologia"], df["crescimento"])
    plt.title("Crescimento")
    plt.xticks(rotation=45)

    # Vagas
    plt.subplot(1,3,3)
    plt.bar(df["tecnologia"], df["variacao"])
    plt.title("Variaçao")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()