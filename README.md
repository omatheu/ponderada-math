# Complexidade Ciclomática

Projeto desenvolvido como atividade ponderada da disciplina de Matemática, com o objetivo de estudar e aplicar o conceito de **complexidade ciclomática** na análise de software.

## O que é Complexidade Ciclomática?

A complexidade ciclomática é uma métrica de software proposta por Thomas J. McCabe (1976) que mede a complexidade estrutural de um programa a partir do seu **grafo de fluxo de controle**. Ela indica o número de caminhos linearmente independentes que existem no código, sendo calculada pela fórmula:

```
M = E - N + 2P
```

Onde:
- **M** = complexidade ciclomática
- **E** = número de arestas do grafo
- **N** = número de vértices (nós) do grafo
- **P** = número de componentes conectados

Quanto maior o valor de M, maior a complexidade do código e maior o número mínimo de casos de teste necessários para cobrir todos os caminhos.

## Sobre o Projeto

O programa implementa uma **calculadora simples** (soma, subtração, multiplicação e divisão) e constrói o **grafo de fluxo de controle** correspondente para calcular sua complexidade ciclomática de forma manual.

### Grafo de Fluxo de Controle
```mermaid
flowchart TD
    A[Início] --> B[Ler num1]
    B --> C[Ler num2]
    C --> D[Ler operação]

    D --> E{Operação == SOMA?}
    E -- Sim --> F[resultado = num1 + num2]
    E -- Não --> G{Operação == SUBTRACAO?}

    G -- Sim --> H[resultado = num1 - num2]
    G -- Não --> I{Operação == MULTIPLICACAO?}

    I -- Sim --> J[resultado = num1 * num2]
    I -- Não --> K{Operação == DIVISAO?}

    K -- Sim --> L{num2 != 0?}
    K -- Não --> M[Operação inválida]

    L -- Sim --> N[resultado = num1 / num2]
    L -- Não --> O[Erro: divisão por zero]

    F --> P[Fim]
    H --> P
    J --> P
    N --> P
    O --> P
    M --> P
```

### Estrutura

```
complexidade-ciclomatica/
├── src/
│   └── complexidade.py   # Código principal
└── README.md
```

### O que o código faz

1. **Executa a calculadora** - recebe dois números e uma operação do usuário
2. **Constrói o grafo de fluxo de controle** - mapeia todos os nós e arestas do fluxo da função `calcular()`
3. **Calcula a complexidade ciclomática** - aplica a fórmula M = E - N + 2P e exibe as métricas

## Setup do Ambiente

```bash
# Criar o ambiente virtual
python -m venv .venv

# Ativar o ambiente virtual
source .venv/bin/activate        # Linux/macOS
.venv\Scripts\activate           # Windows

# Instalar o Lizard
pip install lizard
```

## Como Executar

```bash
# Executar o programa
python src/complexidade.py

# Executar a análise ciclomática com Lizard
lizard src/
```

## Análise com Lizard

Além do cálculo manual, foi utilizada a ferramenta [Lizard](https://github.com/terryyin/lizard) para validar a análise ciclomática de forma automatizada:

```bash
lizard src/
```

O Lizard analisa o código-fonte e retorna métricas como complexidade ciclomática, número de linhas e quantidade de parâmetros de cada função.

## Tecnologias

- Python 3
- [Lizard](https://github.com/terryyin/lizard) - analisador estático de complexidade ciclomática
