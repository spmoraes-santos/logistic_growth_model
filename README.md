# Simulador de Modelo de Crescimento Populacional Logístico

Este projeto é uma simples simulação em Python do modelo de crescimento populacional logístico. Ele permite que o usuário insira os parâmetros iniciais e visualiza o crescimento da população ao longo do tempo em um gráfico.

## O que é o Modelo Logístico?

O modelo de crescimento logístico é um modelo matemático que descreve o crescimento de uma população em um ambiente com recursos limitados. A curva de crescimento tem o formato de "S" (sigmoide), onde o crescimento é inicialmente exponencial, depois desacelera à medida que a população se aproxima da capacidade de suporte (K) do ambiente.

A equação diferencial que descreve o modelo é:

$$ \frac{dP}{dt} = rP \left(1 - \frac{P}{K}\right) $$

Onde:
-   **P:** é o tamanho da população
-   **t:** é o tempo
-   **r:** é a taxa de crescimento intrínseca
-   **K:** é a capacidade de suporte


Este modelo é baseado na equação proposta por Verhulst (1838, 1845), descrita no livro de Murray.


## Pré-requisitos

*   Python 3.x
*   `matplotlib` (para a visualização dos gráficos)
*   `numpy` (para cálculos numéricos eficientes)

## Instalação

1.  Clone o repositório:
    ```bash
    git clone https://github.com/spmoraes-santos/logistic_growth_model.git
    cd modelo_populacional
    ```

2.  (Opcional, mas recomendado) Crie e ative um ambiente virtual:
    ```bash
    python -m venv venv
    # No Windows
    # venv\Scripts\activate
    # No macOS/Linux
    # source venv/bin/activate
    ```

3.  Instale as dependências. Você pode criar um arquivo `requirements.txt` com o conteúdo abaixo e instalar com `pip install -r requirements.txt`.
    ```
    matplotlib
    numpy
    ```
    Ou instalar manualmente:
    ```bash
    pip install matplotlib numpy
    ```

## Como Usar

Para executar a simulação, rode o script `main.py` a partir do seu terminal:

```bash
python main.py
```

O programa solicitará que você insira os seguintes valores:
-   **População inicial (P0):** O número de indivíduos no início.
-   **Taxa de crescimento (r):** A taxa intrínseca de crescimento da população.
-   **Capacidade de suporte (K):** O tamanho máximo da população que o ambiente pode sustentar.
-   **Tempo máximo da simulação:** A duração da simulação.

Após a inserção dos dados, um gráfico será gerado e exibido, mostrando a curva de crescimento populacional.

# Referências

Murray, J.D. (2002) Mathematical Biology I: An Introduction. 3rd Edition, Springer-Verlag, New York.
https://doi.org/10.1007/b98868