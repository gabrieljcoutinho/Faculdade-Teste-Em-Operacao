# 📊 Análise Estatística de Vendas (7 Dias)

Este projeto realiza uma análise estatística descritiva completa sobre a quantidade de peças vendidas durante o período de uma semana. O objetivo é transformar dados brutos em informações relevantes para a tomada de decisão.

## 🚀 Sobre o Projeto
O código utiliza a biblioteca **Pandas** para processar uma série de dados e calcular métricas estatísticas essenciais, finalizando com uma representação visual dos dados através de um gráfico de caixa (Boxplot).

## 📉 Métricas Calculadas

O sistema processa as seguintes estatísticas:

### 1. Tendência Central e Frequência
* **Média:** Cálculo da média aritmética das vendas.
* **Mediana:** Identificação do valor central da amostra.
* **Frequência Absoluta:** Contagem de ocorrências de cada valor de venda.

### 2. Dispersão e Variabilidade
* **Valores Extremos:** Identificação automática de Máximo e Mínimo.
* **Amplitude (R):** Diferença entre o maior e o menor valor encontrado.
* **Variância e Desvio Padrão:** Medidas de dispersão em torno da média.
* **Coeficiente de Variação:** Expressão da variabilidade em termos percentuais.

### 3. Medidas Separatrizes
O código divide a amostra em partes específicas para análise de distribuição:
* **Quartis:** 25%, 50% e 75% dos dados.
* **Decis:** Divisão em 10 partes iguais.
* **Centis:** Divisão em 100 partes para análise de percentis detalhada.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Pandas:** Biblioteca para manipulação e análise de dados.
* **Matplotlib:** Biblioteca para geração de gráficos.

---

## 📊 Visualização Gráfica
Ao final da execução, o script gera um **Boxplot** customizado (cor vermelha) que permite visualizar:
* A dispersão dos dados.
* A posição da mediana.
* A existência de possíveis valores atípicos (outliers).

## 💻 Exemplo de Uso
Para rodar este script, você precisará ter o Python e as dependências instaladas.

```bash
# Instalar bibliotecas necessárias
pip install pandas matplotlib

# Executar o script
python seu_arquivo.py
