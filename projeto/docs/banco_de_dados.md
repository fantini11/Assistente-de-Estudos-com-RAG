# Banco de Dados — Notas de Estudo

## Álgebra Relacional
A álgebra relacional é a base teórica das linguagens de consulta em bancos de dados relacionais.
As operações fundamentais são: seleção (σ), projeção (π), união (∪), diferença (−), produto
cartesiano (×) e junção (⋈). A partir dessas operações básicas é possível derivar outras, como
interseção e divisão. Toda consulta SQL pode, em teoria, ser reescrita como uma expressão de
álgebra relacional equivalente, o que é justamente o que o otimizador de consultas faz internamente.

## SQL — DDL e DML
DDL (Data Definition Language) trata da definição da estrutura do banco: CREATE TABLE, ALTER TABLE,
DROP TABLE. DML (Data Manipulation Language) trata da manipulação dos dados: SELECT, INSERT, UPDATE,
DELETE. É importante lembrar que operações DDL geralmente fazem commit automático (auto-commit) em
bancos como o PostgreSQL e o MySQL, enquanto DML pode ser revertida com ROLLBACK dentro de uma
transação.

## Índices e Estruturas B+ Tree
Índices aceleram buscas ao custo de espaço extra e overhead em operações de escrita. A estrutura
mais usada é a B+ Tree, onde todos os dados ficam nas folhas e os nós internos servem apenas como
guia de navegação, permitindo buscas em tempo O(log n) e varreduras sequenciais eficientes pelas
folhas (que são ligadas entre si). O fator de bloco (block factor) determina quantos ponteiros/chaves
cabem em cada nó, e impacta diretamente a altura da árvore e o número de acessos a disco necessários.

## Otimização de Consultas
O otimizador de consultas transforma uma árvore de consulta inicial em uma árvore mais eficiente
usando regras heurísticas, como: aplicar seleções o mais cedo possível (antes de junções), realizar
projeções cedo para reduzir o tamanho das tuplas, e escolher a ordem de junção que minimize
resultados intermediários. O custo de uma consulta é estimado com base em estatísticas do catálogo
do banco, como número de tuplas, seletividade e existência de índices.

## Transações e Concorrência
Uma transação deve respeitar as propriedades ACID: Atomicidade, Consistência, Isolamento e
Durabilidade. Recuperabilidade (recoverability) garante que uma transação só faz commit depois que
todas as transações das quais ela leu dados também tenham feito commit. Serializabilidade pode ser
verificada através de um grafo de precedência (precedence graph): se o grafo não tiver ciclos, o
escalonamento (schedule) é serializável. Protocolos de timestamp ordenam transações pela ordem de
chegada, usando marcas de tempo para decidir se uma operação de leitura ou escrita deve ser aceita
ou rejeitada.
