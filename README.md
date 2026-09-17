# 💰 Sistema Bancário em Python - POO

📌 Projeto desenvolvido durante o **Bootcamp Python Developer da DIO**.

Este desafio representa a evolução do sistema bancário criado anteriormente, aplicando conceitos de **Programação Orientada a Objetos (POO)** para modelar clientes, contas e transações de forma mais organizada e reutilizável.

---

## 🎯 Objetivo

Implementar um sistema bancário utilizando Programação Orientada a Objetos, substituindo estruturas baseadas em dicionários por objetos e seguindo o diagrama UML proposto pela DIO.

---

## ⚙️ Funcionalidades

### 💵 Depósito

* Permite adicionar valores positivos ao saldo da conta.
* Registra a movimentação no histórico de transações.

### 💸 Saque

* Limite de até 3 saques por conta.
* Valor máximo de R$ 500,00 por saque.
* Verifica saldo disponível antes da operação.
* Registra a movimentação no histórico.

### 📄 Extrato

* Exibe todas as movimentações realizadas.
* Mostra o saldo atualizado da conta.

### 👤 Cadastro de Clientes

* Cadastro de clientes do tipo Pessoa Física.
* Armazena:

  * Nome completo
  * Data de nascimento
  * CPF
  * Endereço
* Impede o cadastro de CPFs duplicados.

### 🏦 Criação de Contas

* Criação de contas correntes vinculadas a clientes.
* Agência fixa: **0001**.
* Número da conta gerado automaticamente.
* Um cliente pode possuir mais de uma conta.

### 📋 Listagem de Contas

* Exibe todas as contas cadastradas.
* Mostra agência, número da conta e titular.

### 📚 Histórico de Transações

* Armazena depósitos e saques realizados.
* Permite consulta das movimentações da conta.

---

## 🏗️ Modelagem Orientada a Objetos

O sistema foi desenvolvido utilizando as seguintes classes:

* Cliente
* PessoaFisica
* Conta
* ContaCorrente
* Historico
* Transacao
* Deposito
* Saque

### Conceitos Aplicados

* Classes e Objetos
* Herança
* Encapsulamento
* Abstração
* Classes Abstratas (ABC)
* Polimorfismo
* Iteradores
* Decorators

---

## 🛠️ Tecnologias Utilizadas

* Python 3

---

## 🚀 Como Executar

1. Clone o repositório:

```bash
git clone https://github.com/lidianofelicio/sistema_bancario_em_python.git
```

2. Acesse a pasta do projeto:

```bash
cd sistema-bancario-python
```

3. Execute o arquivo:

```bash
python sistema_bancario_poo.py
```

---

## 📚 Aprendizados

Durante o desenvolvimento deste projeto foram praticados:

* Programação Orientada a Objetos (POO)
* Herança
* Encapsulamento
* Abstração
* Classes Abstratas
* Métodos e propriedades
* Estruturas condicionais
* Estruturas de repetição
* Manipulação de listas
* Tratamento de exceções
* Organização e reutilização de código

---

## 📂 Estrutura do Projeto

```text
sistema-bancario-python/
│
├── desafio-01/
├── desafio-02/
├── desafio-03/
│   └── sistema_bancario_poo.py
│
├── README.md
└── .gitignore
```

---

## 👨‍💻 Autor

Desenvolvido por **Lidiano Felício** 🚀

Projeto desenvolvido durante o Bootcamp Python Developer da DIO.
