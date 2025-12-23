# Sistema de Controle de Gastos em Python

Projeto desenvolvido em Python com foco em lógica de programação, manipulação de listas e dicionários, leitura e escrita de arquivos JSON e interação via terminal.

Este projeto foi construído passo a passo, com o objetivo de aprendizado prático e consolidação dos fundamentos da linguagem Python.

---

## Funcionalidades

O sistema permite ao usuário:

Adicionar gastos (descrição, valor e categoria)
Listar todos os gastos cadastrados
Visualizar o total gasto
Salvar os dados automaticamente em arquivo JSON
Carregar os gastos ao iniciar o programa

---

## Conceitos de Python praticados

Durante o desenvolvimento deste projeto, foram trabalhados os seguintes conceitos:

* Variáveis e tipos de dados
* Estruturas condicionais (`if`, `elif`, `else`)
* Estruturas de repetição (`while`, `for`)
* Listas e dicionários
* Função `len()`
* Entrada e saída de dados (`input`, `print`)
* Manipulação de arquivos (`open`, `with`)
* Módulo `json`
* Tratamento de exceções (`try / except`)
* Boas práticas de organização de código

---

## Estrutura do Projeto

```
controle_gastos/
│
├── controle_gastos.py   # Código principal do sistema
├── gastos.json          # Arquivo gerado automaticamente para salvar os gastos
└── README.md            # Documentação do projeto
```

---

##  Como executar o projeto

1. Certifique-se de ter o ython 3 instalado
2. Clone este repositório ou baixe os arquivos
3. No terminal, navegue até a pasta do projeto
4. Execute o comando:

```bash
python controle_gastos.py
```

---

## Próximas melhorias (ideias)

* Refatorar o código em funções
* Tratar erros de entrada do usuário (`try/except` no input)
* Formatar valores monetários
* Criar filtros por categoria
* Evoluir para orientação a objetos (OOP)