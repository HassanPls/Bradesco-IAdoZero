# Bradesco - Agentes de IA do Zero a Prática

Repositório de estudos e exercícios de Python e Inteligência Artificial desenvolvidos durante o programa **Bradesco - Agentes de IA do Zero a Prática**, promovido pela [DIO](https://www.dio.me/) em parceria com o Bradesco.

O conteúdo acompanha a evolução dos fundamentos da linguagem até aplicações práticas com dados. O destaque é o projeto de **Detecção de Anomalias em Transações em Python**, que explora como identificar possíveis fraudes em transações financeiras usando aprendizado de máquina.

## Projeto em destaque: detecção de anomalias

O notebook [`Anomalias.ipynb`](learningPython02/07-ProjetoAnomalias/Anomalias.ipynb) usa um conjunto de dados público de transações com cartão de crédito e trata a identificação de fraude como um problema de classificação binária:

- `Class = 0`: transação legítima;
- `Class = 1`: transação classificada como fraude.

Fraudes são muito menos frequentes do que transações legítimas. Por isso, o projeto aborda o desbalanceamento entre as classes e demonstra por que a acurácia, sozinha, não é suficiente para avaliar um modelo.

### Etapas exploradas

1. Carregamento dos dados com **pandas** diretamente de uma URL pública.
2. Inspeção inicial e análise da proporção entre as classes.
3. Engenharia de atributos: transformação logarítmica do valor da transação e padronização.
4. Separação dos dados em treino e teste, preservando a proporção das classes.
5. Treinamento e comparação de modelos:
   - Regressão Logística;
   - Random Forest com pesos para lidar com o desbalanceamento;
   - XGBoost.
6. Exploração de estratégias de balanceamento, como undersampling e SMOTE.
7. Avaliação com relatório de classificação, curva ROC, curva Precision-Recall e ajuste do limiar de decisão.

### Como executar

O notebook pode ser aberto no [Google Colab](https://colab.research.google.com/) ou em um ambiente Jupyter com Python instalado. Ele busca os dados pela internet, portanto é necessário ter conexão para executar a célula de carregamento.

Para instalar as bibliotecas utilizadas em um ambiente local:

```bash
python -m pip install pandas numpy scikit-learn matplotlib imbalanced-learn xgboost
```

Em seguida, abra `learningPython02/07-ProjetoAnomalias/Anomalias.ipynb` no Jupyter Notebook, JupyterLab ou VS Code e execute as células em ordem.

### Observações sobre os resultados

Este notebook é um exercício didático, não um sistema de detecção de fraude pronto para uso. Os resultados dependem do conjunto de dados, da preparação dos atributos, do modelo e do limiar escolhido; em um cenário real, falsos positivos e falsos negativos têm custos diferentes e precisam ser avaliados com cuidado.

Para evitar vazamento de informação, transformações como a padronização devem ser ajustadas apenas com os dados de treino. Da mesma forma, técnicas de reamostragem, como SMOTE, devem ser aplicadas somente ao conjunto de treino — idealmente dentro de um pipeline. Esses cuidados são importantes ao evoluir o notebook para uma avaliação mais rigorosa.

## Organização do repositório

```text
.
├── learningPython01/
│   ├── 00-Basicos/
│   ├── 01-Operadores/
│   ├── 02-Estruturas/
│   ├── 03-Strings/
│   ├── 04-Exceções/
│   └── 05-desafios/
├── learningPython02/
│   ├── 00-Listas/
│   ├── 01-Dicionarios/
│   ├── 02-Funções/
│   ├── 03-Arquivos/
│   ├── 04-Dados/
│   ├── 05-Automação/
│   ├── 06-Desafios/
│   └── 07-ProjetoAnomalias/
└── prompts/
```

- **`learningPython01`**: exercícios introdutórios de Python, operadores, estruturas, strings, exceções e desafios.
- **`learningPython02`**: listas, dicionários, funções, arquivos, manipulação de dados, automação, desafios e o projeto de anomalias.
- **`prompts`**: arquivos de apoio relacionados a prompts e contexto do projeto.

## Objetivos de aprendizado

- Consolidar a lógica de programação e os fundamentos de Python.
- Praticar leitura, organização e análise de dados.
- Conhecer etapas de um fluxo de aprendizado de máquina supervisionado.
- Entender os desafios de classificação em bases desbalanceadas.
- Comparar modelos e interpretar métricas além da acurácia.

> Repositório educacional e em evolução, criado para acompanhar os estudos do programa.
