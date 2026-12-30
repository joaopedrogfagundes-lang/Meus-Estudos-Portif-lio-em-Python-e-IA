# 📊 Análise e Automação de Vendas

Projeto em Python para consolidação e análise de bases de dados de vendas de múltiplas lojas, gerando tabelas de desempenho e gráficos interativos.

## 🚀 O que o projeto faz
1. Lê automaticamente todos os arquivos `.csv` de vendas dentro da pasta `Vendas`.
2. Consolida os dados em uma única tabela utilizando `pandas`.
3. Calcula:
   - Produto mais vendido (em quantidade).
   - Produto com maior faturamento.
   - Faturamento total por loja/cidade.
   - Visão detalhada por produto, loja e data (ordenada por faturamento e quantidade).
4. Gera um gráfico de barras interativo de faturamento por loja usando `plotly`.

## 🛠️ Como executar no seu computador

1. **Clone ou baixe** este repositório.
2. Certifique-se de que a pasta `Vendas` está no mesmo diretório do arquivo `.ipynb`.
3. Abra o terminal na pasta do projeto e instale as bibliotecas necessárias:
   ```bash
   pip install -r requirements.txt