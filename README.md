# Calculadora Simples CLI em Python 🐍

Este é um projeto de uma calculadora interativa via Linha de Comando (CLI) desenvolvida em Python. O objetivo principal deste projeto foi consolidar conceitos fundamentais de programação, evoluindo de uma estrutura sequencial simples para um código modularizado, robusto e com tratamento de exceções.

## 🚀 Funcionalidades

- **Operações Matemáticas Básicas:** Soma, subtração, multiplicação e divisão.
- **Estrutura de Repetição Contínua:** O programa roda em um loop contínuo (`while True`), permitindo múltiplos cálculos consecutivos até que o usuário decida sair de forma voluntária.
- **Tratamento de Exceções (`try/except`):** O sistema é blindado contra entradas inválidas de dados (como letras ou símbolos onde deveriam ser números), evitando que o programa trave em tempo de execução (`ValueError`).
- **Validação Lógica:** Bloqueio inteligente contra divisões por zero com mensagens de orientação ao usuário.
- **Interface Colorida no Terminal:** Utilização de códigos de escape ANSI para formatação de texto e feedback visual (mensagens de sucesso em verde e erros em vermelho).
- **Formatação Numérica:** Exibição de resultados com precisão limitada a duas casas decimais (`:.2f`).

## 🛠️ Conceitos Praticados

- Lógica de programação e estruturas condicionais encadeadas (`if/elif/else`).
- Modularização e escopo de variáveis através da criação de funções puras com parâmetros (`def`).
- Controle de fluxo e tratamento de erros com `try/except/continue/break`.
- Experiência do usuário (UX) básica em interfaces textuais.

## 📋 Como executar o projeto

Para rodar a calculadora no seu computador, certifique-se de ter o Python instalado e execute o seguinte comando no terminal:

```bash
python calculadora.py
```

---
Desenvolvido com dedicação por **Francisco Rodrigues** (Valérios TechLabs).
