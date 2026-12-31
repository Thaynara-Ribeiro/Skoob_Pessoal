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

# 📚 Skoob Pessoal — versão 1.1

Aplicação de linha de comando (CLI) em Python desenvolvida para registrar, organizar e acompanhar leituras mensais. 

Quando comparamos com a versão anterior tivemos alguns avanços quando analisamos o fechamento do programa, estamos ciente que antes o While encerra sem o consolidado de leituras, já na versão atual o programa calcula fora do While exibindo na tela o total + distribuição mensal, na exibição dos meses a verão anterior mostrava unicamente o número bruto (Mês 1, Mês 3...) com o mapeamento dos meses via .get() mostramos o nome do mês correspondente (Janeiro, Fevereiro, Março...) na ordem do resumo não tínhamos uma ordenação especificas de chaves, mas na versão atual utilizamos o sorted para listar os meses em ordem crescente independente da ordem de cadastro, tivemos também uma tratativa no retorno ao usuário, pois, dependendo das leituras realizadas no mês o programa será capaz de aplicar um retorno utilizando (Pluralização Condicional) Livro ou Livros. Exemplo: "Você leu 3 livros" ou "Você leu 1 livro".

## 🚀 Conceitos e Habilidades Aplicadas

* **Estruturas aninhadas e agregação:** Combinar listas de dicionários (livros) com dicionário de frequência (contagem_por_mes), usando colchetes [mes] como chave (rótulo), não como índice posicional.
* **Acesso defensivo a dicionários:** Usar .get(chave, fallback) em vez de indexação direta quando há risco de chave ausente ou fora do esperado.
* **Validação de entrada e UX de CLI:** .strip(), .isdigit(), checagem de intervalo 1..12, mensagens de vazio e continue para recuperar o fluxo.
* **Leitura de código e revisão incremental:** Identificar NameError (uso de mes no lugar livro["mes"]) bugs de estado preso fora de laço e reuso de constantes antes de commit.

## 🗺️ Próximos Passos

* **v1.2:** Refatorar validações e ações do menu em funções reutilizáveis.
* **v2.0:** Salvar e carregar os registros automaticamente em arquivo `JSON`.

## ▶️ Como Executar (Versão Selecionada)

Com o Python 3 instalado, execute no terminal:

```bash
python3 Skoob-Pessoal/versao-1.0/skoob.py
python3 Skoob-Pessoal/versao-1.1/skoob.py
