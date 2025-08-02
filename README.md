# Memento Mori: Visualizador de Tempo de Vida

> "Lembre-se de que você vai morrer. Use seu tempo com sabedoria."

Este é um projeto de aplicação web construído com **Flask (Python)** que serve como uma ferramenta visual e interativa para a reflexão sobre a finitude da vida. Baseado no conceito filosófico do *Memento Mori*, a aplicação coleta dados do usuário sobre sua rotina e hábitos para projetar como o tempo de uma vida (estimada em 75 anos) é gasto, incentivando uma utilização mais consciente e proposital do tempo que resta.

## Sumário

- [Sobre o Projeto](#sobre-o-projeto)
- [Screenshots](#screenshots)
- [Principais Funcionalidades](#principais-funcionalidades)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Como Executar o Projeto](#como-executar-o-projeto)
- [Licença](#licença)

## Sobre o Projeto

A ideia central é transformar dados abstratos (horas gastas dormindo, trabalhando, etc.) em visualizações impactantes que provocam uma reflexão imediata no usuário. A aplicação calcula e exibe:

- O percentual de vida que já passou.
- O tempo restante em anos, semanas, dias e um contador de segundos em tempo real.
- Um calendário visual da vida em semanas, onde cada quadrado representa uma semana.
- Gráficos que detalham a alocação de tempo em um dia típico e ao longo de toda a vida.

Além da reflexão, o projeto inclui uma seção de "Chamada para Ação" (CTA), demonstrando como uma ferramenta como esta pode ser integrada a uma estratégia de venda de produtos digitais, como um curso sobre filosofia estóica.

## Screenshots

**Página Inicial (Formulário de Entrada)**
*Onde o usuário insere seus dados sobre rotina e hábitos.*



**Página de Resultados (Análise Visual)**
*Exibe todas as estatísticas, gráficos e a grade da vida em semanas.*



**(Lembre-se de substituir os links acima por screenshots reais do seu projeto!)**

## Principais Funcionalidades

- **Cálculo de Tempo de Vida:** Calcula o tempo vivido e restante com base na data de nascimento e uma expectativa de vida de 75 anos.
- **Contador Regressivo:** Um contador de segundos dinâmico para reforçar a urgência e a passagem do tempo.
- **Vida em Semanas:** Uma grade visual com 3.900 quadrados (75 anos x 52 semanas), mostrando as semanas que já passaram e as que ainda virão.
- **Gráficos Interativos (Chart.js):**
  - **Gráfico de Rosca:** Mostra a distribuição de um dia típico de 24 horas.
  - **Gráfico de Barras Empilhadas:** Visualiza como os 75 anos de vida são divididos entre sono, trabalho, lazer, etc.
  - **Gráfico de Barras Comparativo:** Compara diretamente o total de anos dedicados a cada atividade principal.
- **Tabela de Resumo:** Apresenta os valores totais de tempo (em anos, meses, dias...) para cada atividade ao longo da vida.
- **Reflexão Final:** Uma mensagem poderosa e personalizada sobre o tempo restante com a família para provocar uma reflexão mais profunda.
- **Chamada para Ação (CTA):** Uma seção de marketing integrada que oferece um curso para ajudar o usuário a agir sobre a reflexão que a ferramenta provocou.

## Tecnologias Utilizadas

- **Backend:**
  - ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
  - ![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
- **Frontend:**
  - ![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
  - ![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white) (com Variáveis, Flexbox e Grid)
  - ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
- **Bibliotecas:**
  - **Chart.js:** Para a criação dos gráficos interativos.
  - **Chart.js Datalabels Plugin:** Para exibir os valores diretamente nos gráficos.

## Estrutura do Projeto

```
memento_mori/
├── static/
│   └── css/
│       └── style.css       # Folha de estilos principal
├── templates/
│   ├── index.html          # Página inicial com o formulário
│   └── resultado.html      # Página que exibe os resultados
└── app.py                  # Lógica do backend com Flask
```

## Como Executar o Projeto

Siga os passos abaixo para executar a aplicação em seu ambiente local.

### Pré-requisitos

- Python 3.6 ou superior
- `pip` (gerenciador de pacotes do Python)

### Instalação

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/seu-usuario/memento_mori.git
    cd memento_mori
    ```

2.  **Crie e ative um ambiente virtual (recomendado):**
    - No macOS/Linux:
      ```bash
      python3 -m venv venv
      source venv/bin/activate
      ```
    - No Windows:
      ```bash
      python -m venv venv
      .\venv\Scripts\activate
      ```

3.  **Instale as dependências:**
    O único requisito para este projeto é o Flask.
    ```bash
    pip install Flask
    ```

4.  **Execute a aplicação:**
    ```bash
    flask run
    ```
    Ou, alternativamente:
    ```bash
    python app.py
    ```

5.  **Acesse no navegador:**
    Abra seu navegador e acesse [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

---
