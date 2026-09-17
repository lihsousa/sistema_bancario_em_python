# Sistema Bancário em Python

Projeto desenvolvido durante o **Bootcamp Python Developer da DIO**, com foco na prática de conceitos de **Programação Orientada a Objetos (POO)**.

## Sobre o projeto

O sistema simula operações bancárias básicas em terminal, permitindo:

- cadastro de clientes;
- criação de contas;
- depósitos;
- saques;
- consulta de extrato;
- listagem de contas;
- registro do histórico de transações;
- controle de limites de saque e quantidade de transações.

## Conceitos praticados

Durante o desenvolvimento, foram utilizados conceitos como:

- Programação Orientada a Objetos;
- classes e objetos;
- herança;
- encapsulamento;
- abstração;
- polimorfismo;
- propriedades com `@property`;
- métodos de classe com `@classmethod`;
- classes abstratas com `ABC` e `@abstractmethod`;
- iteradores;
- generators com `yield`;
- manipulação de datas com `datetime`.

## Estrutura do projeto

```text
sistema_bancario_em_python/
├── sistema_bancario.py
└── README.md
```

## Como executar

1. Clone o repositório:

```bash
git clone https://github.com/lidianofelicio/sistema_bancario_em_python.git
```

2. Acesse a pasta do projeto:

```bash
cd sistema_bancario_em_python
```

3. Execute o sistema:

```bash
python sistema_bancario.py
```

## Funcionalidades

O menu principal permite executar as seguintes operações:

```text
[d] Depositar
[s] Sacar
[e] Extrato
[nc] Nova conta
[lc] Listar contas
[nu] Novo usuário
[q] Sair
```

## Regras implementadas

Entre as regras de negócio presentes no projeto:

- validação de saldo antes do saque;
- limite máximo por saque;
- limite de quantidade de saques;
- limite de transações por dia;
- associação de contas a clientes;
- histórico de transações;
- consulta de movimentações realizadas.

## Aprendizados

Esse projeto foi importante para praticar a organização do código em classes e responsabilidades diferentes, além de reforçar conceitos de orientação a objetos em Python.

## Contexto

Projeto desenvolvido como parte do **Bootcamp Python Developer — DIO**.

O objetivo principal deste repositório é registrar o aprendizado e a aplicação prática dos conceitos estudados durante a formação.
