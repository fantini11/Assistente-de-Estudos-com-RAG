# Machine Learning — Notas de Estudo

## Desbalanceamento de Classes e SMOTE
Em problemas como detecção de fraude, a classe de interesse (fraude) costuma ser muito menor que a
classe majoritária (transações legítimas). Isso prejudica modelos que otimizam acurácia global, pois
um classificador que sempre prevê "não fraude" já acerta a maioria dos casos. O SMOTE (Synthetic
Minority Over-sampling Technique) gera exemplos sintéticos da classe minoritária interpolando entre
vizinhos próximos no espaço de atributos, em vez de apenas duplicar exemplos existentes, o que reduz
o risco de overfitting em comparação com oversampling simples.

## Métricas de Avaliação
Em datasets desbalanceados, acurácia é uma métrica enganosa. Precision mede a proporção de previsões
positivas que estavam corretas; Recall mede a proporção de casos positivos reais que foram
identificados. O F1-Score é a média harmônica entre precision e recall, e é preferido quando se
busca equilíbrio entre os dois — por exemplo, em detecção de fraude, onde tanto falsos positivos
(bloquear transação legítima) quanto falsos negativos (deixar passar uma fraude) têm custo.

## RAG (Retrieval-Augmented Generation)
RAG é uma técnica que combina um modelo de linguagem (LLM) com um mecanismo de busca em uma base de
conhecimento externa. O pipeline típico envolve: (1) ingestão de documentos, (2) divisão em pedaços
menores (chunking), (3) geração de embeddings vetoriais para cada pedaço, (4) armazenamento desses
vetores em um índice de busca, e (5) na hora da pergunta, buscar os pedaços mais relevantes por
similaridade e injetá-los no prompt enviado ao LLM como contexto. Isso permite que o modelo responda
com base em informações atualizadas ou específicas de domínio, sem precisar ser re-treinado.

## Embeddings e Busca Semântica
Embeddings são representações vetoriais de texto onde a proximidade geométrica reflete similaridade
de significado. Abordagens simples, como TF-IDF, representam texto com base na frequência de termos
ponderada pela raridade deles no corpus, permitindo busca por similaridade de cosseno mesmo sem um
modelo de linguagem neural. Abordagens mais avançadas usam embeddings neurais (como os gerados por
modelos da OpenAI ou sentence-transformers), que capturam relações semânticas mais profundas, como
sinônimos e contexto.
