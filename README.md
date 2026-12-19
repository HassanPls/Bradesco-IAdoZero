# Bradesco - Agentes de IA do Zero a Prática

Repositório de estudos e exercícios de Python e Inteligência Artificial desenvolvidos durante o programa **Bradesco - Agentes de IA do Zero a Prática**, promovido pela [DIO](https://www.dio.me/) em parceria com o Bradesco.

O repositório reúne exercícios de Python, análise de dados, automação, aprendizado de máquina e os primeiros estudos com agentes de IA usando CrewAI.

## Projeto: detecção de anomalias

O notebook [`Anomalias.ipynb`](learningPython02/07-ProjetoAnomalias/Anomalias.ipynb) explora a identificação de possíveis fraudes em transações com cartão de crédito como um problema de classificação. O exercício apresenta preparação de dados, desbalanceamento de classes e comparação de modelos como Regressão Logística, Random Forest e XGBoost, com métricas como precisão, recall e curvas ROC e Precision-Recall.

É um projeto didático para praticar conceitos de aprendizado de máquina, não um sistema de detecção pronto para uso. O notebook carrega dados de uma URL pública e pode ser aberto no Jupyter ou Google Colab.

## Estudos de CrewAI

Na pasta [`CrewAI/`](CrewAI) estão três notebooks introdutórios sobre o framework e a criação de equipes de agentes:

- `fundamentos_crewai_conceitos_ecossistema.ipynb`: visão geral do ecossistema e dos conceitos de agente, tarefa e equipe (`Crew`), com execução sequencial.
- `instalacao_configuracao_crewai.ipynb`: requisitos, instalação local ou no Colab, estrutura de projeto e configuração de credenciais.
- `primeiros_passos_criando_seu_primeiro_agente_com_crewai.ipynb`: criação de agentes com papéis e objetivos diferentes, definição de tarefas e resultados esperados, execução com entradas e observação dos logs.

Os exemplos montam uma equipe com tarefas atribuídas a agentes e executam o fluxo com `kickoff`. Também mostram como direcionar resultados para arquivos Markdown e configurar a chave de API usando variáveis de ambiente ou os Secrets do Colab. As credenciais devem ser mantidas fora do código e nunca adicionadas ao repositório.

Abra os notebooks em um ambiente Jupyter ou no Google Colab e execute as células em ordem. Consulte os próprios notebooks para os comandos de instalação e configuração necessários a cada atividade.

## Organização do repositório

```text
.
├── CrewAI/
│   ├── fundamentos_crewai_conceitos_ecossistema.ipynb
│   ├── instalacao_configuracao_crewai.ipynb
│   └── primeiros_passos_criando_seu_primeiro_agente_com_crewai.ipynb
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
- **`CrewAI`**: fundamentos, instalação e criação de agentes e equipes com CrewAI.
- **`prompts`**: arquivos de apoio relacionados a prompts e contexto do projeto.

## Objetivos de aprendizado

- Consolidar a lógica de programação e os fundamentos de Python.
- Praticar leitura, organização e análise de dados.
- Conhecer conceitos de aprendizado de máquina e classificação de dados.
- Explorar a criação de agentes, tarefas e equipes com CrewAI.

> Repositório educacional e em evolução, criado para acompanhar os estudos do programa.
