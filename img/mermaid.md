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