# 📊 Tech Trends Analyzer

Projeto de análise de tendências de tecnologias usando dados reais do **Google Trends** para auxiliar na tomada de decisão sobre quais tecnologias estudar ou investir.

---

## 🚀 Objetivo

Este projeto coleta dados do Google Trends e analisa:

- **Popularidade atual**
- **Crescimento**
- **Variação**
- **Score de decisão**

O objetivo é identificar tecnologias com maior potencial de crescimento com base em dados reais.

---

## 📈 Exemplo de Resultado

| Tecnologia       | Popularidade | Crescimento | Variação  | Popularidade Norm | Crescimento Norm | Variação Norm | Score    |
|------------------|--------------|-------------|-----------|-------------------|------------------|---------------|----------|
| Kubernetes       | 52.94        | 24          | 18.05     | 0.693             | 1.000            | 0.936         | 33.79    |
| Docker           | 63.88        | -13         | 14.95     | 0.837             | 0.301            | 0.775         | 26.14    |
| React            | 76.31        | -24         | 9.10      | 1.000             | 0.094            | 0.472         | 26.05    |
| Python           | 70.16        | -19         | 10.69     | 0.919             | 0.188            | 0.554         | 25.57    |
| Cloud Computing  | 36.09        | 13          | 19.04     | 0.472             | 0.792            | 0.987         | 24.04    |
| TypeScript       | 64.01        | -27         | 13.48     | 0.838             | 0.037            | 0.699         | 21.55    |
| JavaScript       | 65.74        | -29         | 10.82     | 0.861             | 0.000            | 0.561         | 20.84    |
| Node.js          | 30.38        | 9           | 19.28     | 0.398             | 0.716            | 1.000         | 20.64    |
| GraphQL          | 46.68        | -15         | 16.23     | 0.611             | 0.264            | 0.842         | 19.04    |

---
![Gráfico de Tendências](img/amostra.png)
## 📊 Gráficos de Tendências

O projeto também gera gráficos comparando tecnologias ao longo do tempo:

- **Popularidade ao longo do tempo**
- **Crescimento comparativo**
- **Score final**

---

## 🧠 Como Funciona

O projeto segue os seguintes passos:

1. **Coleta dados do Google Trends** usando Pytrends.
2. **Calcula métricas**:
   - Popularidade média
   - Crescimento
   - Variação
3. **Normaliza os valores** para comparação.
4. **Cria score de decisão** com base nas métricas.
5. **Gera tabela final** com os resultados.
6. **Produz gráficos de tendências** para visualização.

---

## 🛠️ Tecnologias Utilizadas

- **Python**
- **Pandas**
- **Matplotlib**
- **Pytrends**
- **Numpy**

---

## 📦 Instalação

Clone o repositório:

```bash
git clone git@github.com:juliocesar06/Analisar-Thrends.git
