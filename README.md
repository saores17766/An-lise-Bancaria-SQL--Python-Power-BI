## 🚀 Projeto de Portfólio para Área de Dados e Bancária

# 📊 Análise Financeira – Banco Projeto

## 📌 Visão Geral

Este projeto simula um ambiente bancário com o objetivo de analisar dados financeiros de clientes e apoiar decisões de crédito.

A solução integra **banco de dados relacional (SQLite)**, **processamento em Python** e **visualização em Power BI**, permitindo transformar dados brutos em insights estratégicos.

---

## 🎯 Objetivo

Desenvolver uma aplicação completa de análise de dados financeiros capaz de:

* Consolidar informações de clientes, contas, transações e empréstimos
* Identificar padrões de comportamento financeiro
* Detectar clientes com risco de inadimplência
* Realizar análise de crédito automatizada

---

## 🛠️ Tecnologias Utilizadas

* **SQLite** → armazenamento e modelagem dos dados
* **Python** → consultas, processamento e geração de relatórios
* **Power BI** → criação de dashboards interativos

---

## 🗂️ Estrutura do Projeto

```
projeto_sqlite/
│
├── banco_projeto.db        # Banco de dados SQLite
├── Analise.py              # Script Python para consultas
├── Power BI.Banco.pbix     # Dashboard interativo
└── README.md               # Documentação do projeto
```

---

## 🧠 Modelagem de Dados

O banco de dados é composto pelas seguintes tabelas:

* **clientes** → informações pessoais e score de crédito
* **contas** → saldo e tipo de conta
* **transacoes** → movimentações financeiras
* **emprestimos** → valores e status (em dia / atrasado)

---

## 💡 Análise de Crédito (Diferencial)

Foi implementada uma regra de negócio para classificação de clientes:

* **APROVADO** → score ≥ 650 e renda ≥ 3000
* **NEGADO** → demais casos

Essa lógica foi aplicada via SQL e integrada ao dashboard, simulando um modelo básico de decisão bancária.

---

## 📊 Dashboard (Power BI)

O dashboard permite análise interativa dos dados com:

* 📈 **Saldo por Cliente**
* 🔄 **Número de Transações por Cliente**
* ⚠️ **Indicador de Empréstimos Atrasados**
* 🎯 **Classificação de Crédito (Aprovado/Negado)**
* 🎛️ **Filtros dinâmicos por cliente e status**

---

## 📈 Principais Insights

* Clientes com maior renda apresentam maior volume de movimentações
* Foi identificado cliente com empréstimo em atraso (risco de inadimplência)
* A análise de crédito permite segmentar clientes elegíveis para novos produtos financeiros
* Possibilidade de priorizar clientes com maior potencial de retorno

---

## 🐍 Funcionalidades em Python

O script permite:

* Resumo de transações por cliente
* Ranking de clientes por saldo
* Identificação de empréstimos atrasados

Execução via terminal com menu interativo.

---

## ▶️ Como Executar o Projeto

### 1. Banco de Dados

Abrir o arquivo `.db` no DB Browser for SQLite ou conectar via Python.

### 2. Python

```bash
python Analise.py
```

### 3. Power BI

Abrir o arquivo `.pbix` para visualizar o dashboard.

---

## 🚀 Possíveis Melhorias Futuras

* Implementação de modelo de machine learning para crédito
* Integração com APIs financeiras
* Automatização de atualização de dados
* Deploy do dashboard online

---

## 👨‍💻 Autor

Projeto desenvolvido para fins de estudo e demonstração de habilidades em análise de dados aplicada ao setor bancário.

---

## 🏆 Destaque

Este projeto demonstra a capacidade de:

✔ Trabalhar com banco de dados relacional
✔ Realizar análises com SQL e Python
✔ Criar dashboards profissionais
✔ Aplicar regras de negócio (análise de crédito)

---

