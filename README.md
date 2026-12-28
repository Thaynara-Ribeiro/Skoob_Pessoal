# 📚 Skoob Pessoal (CLI) — versão 1.0

![License](https://img.shields.io/badge/License-MIT-green)
![Python](https://img.shields.io/badge/Python-3.11+-blue)

Aplicação de linha de comando (CLI) em Python desenvolvida para registrar, organizar e acompanhar leituras mensais. O foco principal desta primeira versão é a construção de lógica do zero, manipulação dinâmica de estruturas de dados e validação defensiva de entradas no terminal.

---

## 🚀 Conceitos e Habilidades Aplicadas

* **Estruturas de Repetição:** Controle de fluxo contínuo com `while` e iterações sobre registros com `for`.
* **Listas e Dicionários:** Armazenamento dinâmico de livros como dicionários (`titulo`, `mes`, `resumo`) dentro de uma lista principal (`append` e acesso por chave/índice).
* **Menu Interativo (CLI):** Navegação por opções para listar todos os livros, adicionar novos registros, filtrar por mês e exibir o resumo anual ao encerrar.
* **Programação Defensiva:** Sanitização de texto com `.strip()`, checagem de lista vazia (`if not livros:`), validação numérica com `.isdigit()` e verificação de intervalo (`1` a `12`).
* **Filtros e Contadores:** Busca condicional por mês com uso de variável contadora (`encontrados`) para numerar resultados e tratar casos sem registros.

---

## 📂 Funcionalidades da Versão (v1.0)

* **[1] Listar Livros:** Exibe todas as leituras cadastradas com numeração amigável (base 1), mês e resumo.
* **[2] Adicionar Livros:** Cadastra título, mês de leitura (`1` a `12`) e resumo curto com validação de entrada.
* **[3] Listar por Mês:** Filtra e exibe apenas os livros registrados no mês informado pelo usuário.
* **[4] Sair / Resumo Anual:** Encerra o programa e apresenta o total de livros lidos (`len(livros)`).

---
## 🗺️ Próximos Passos

* **v1.1:** Adicionar contagem de livros por mês no resumo anual.
* **v1.2:** Refatorar validações e ações do menu em funções reutilizáveis.
* **v2.0:** Salvar e carregar os registros automaticamente em arquivo `JSON`.

## ▶️ Como Executar (Versão Selecionada)

Com o Python 3 instalado, execute no terminal:

```bash
Skoob-Pessoal/versao-1.0/skoob.py



