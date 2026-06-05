# 💰 Sistema Bancário em Python

📌 Este projeto foi desenvolvido como parte do bootcamp **Python Developer da DIO**.

O objetivo é praticar lógica de programação, estruturas de dados e modularização utilizando Python, através da criação de um sistema bancário executado no terminal.

---

## 🎯 Objetivo

Desenvolver um sistema bancário capaz de realizar operações financeiras e gerenciar clientes e contas correntes.

---

## ⚙️ Funcionalidades

### 💵 Depósito

* Permite adicionar valores positivos ao saldo.
* Registra a movimentação no extrato.

### 💸 Saque

* Limite de 3 saques por execução.
* Valor máximo de R$ 500,00 por saque.
* Verifica saldo disponível antes da operação.
* Registra a movimentação no extrato.

### 📄 Extrato

* Exibe todas as movimentações realizadas.
* Mostra o saldo atualizado da conta.

### 👤 Cadastro de Usuários

* Permite cadastrar clientes do banco.
* Armazena:

  * Nome completo
  * Data de nascimento
  * CPF
  * Endereço
* Impede o cadastro de CPFs duplicados.

### 🏦 Criação de Conta Corrente

* Cria contas vinculadas a usuários cadastrados.
* Agência fixa: **0001**.
* Número da conta gerado automaticamente de forma sequencial.
* Um usuário pode possuir mais de uma conta.

### 📋 Listagem de Contas

* Exibe todas as contas cadastradas.
* Mostra agência, número da conta e titular.

---

## 🛠️ Tecnologias Utilizadas

* Python 3

---

## 🚀 Como Executar

1. Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

2. Acesse a pasta do projeto:

```bash
cd sistema-bancario-python
```

3. Execute o arquivo:

```bash
python sistema_bancario.py
```

---

## 📚 Aprendizados

Neste projeto pratiquei:

* Funções (`def`)
* Argumentos posicionais e nomeados
* Estruturas de repetição (`while`)
* Estruturas condicionais (`if`, `elif`, `else`)
* Manipulação de strings
* Listas
* Dicionários
* List Comprehension
* Tratamento de exceções (`try/except`)
* Modularização de código
* Boas práticas de organização de programas

---

## 📂 Estrutura do Projeto

```text
sistema-bancario-python/
│
├── sistema_bancario.py
├── README.md
└── .gitignore
```

---

## 👨‍💻 Autor

Desenvolvido por **Lidiano Felício** 🚀

Projeto desenvolvido durante o Bootcamp Python Developer da DIO.
