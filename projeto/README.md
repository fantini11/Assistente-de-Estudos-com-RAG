# Assistente de Estudos com RAG

Assistente que responde perguntas com base em anotações de estudo (Markdown/texto),
usando uma pipeline de **RAG (Retrieval-Augmented Generation)** conectada a um LLM
(Anthropic Claude ou OpenAI GPT).

Projeto criado para praticar, na prática, os conceitos por trás de sistemas como
chatbots de documentação, assistentes internos de empresa e ferramentas de estudo
com IA Generativa.

## Como funciona (pipeline RAG)

```
docs/*.md  →  chunking.py  →  retrieval.py  →  generation.py  →  resposta
 (fontes)     (divide em      (TF-IDF +        (monta prompt
              pedaços)         cosine sim.)      e chama o LLM)
```

1. **Ingestão** (`chunking.py`): lê os arquivos `.md`/`.txt` da pasta `docs/`.
2. **Chunking**: divide cada documento em pedaços menores (por parágrafo, com
   sobreposição/*overlap* entre pedaços para não cortar contexto no meio).
3. **Embeddings + Indexação** (`retrieval.py`): cada chunk é transformado em um
   vetor usando TF-IDF (via scikit-learn). Isso roda 100% local, sem custo e
   sem depender de API — o mesmo lugar onde entraria uma API de embeddings
   neurais (ex: `text-embedding-3-small` da OpenAI) caso o projeto evolua.
4. **Busca semântica**: dada uma pergunta, calculamos a similaridade de
   cosseno entre o vetor da pergunta e todos os chunks, retornando os `top_k`
   mais relevantes.
5. **Geração** (`generation.py`): os chunks recuperados são injetados como
   contexto em um prompt, que é enviado a um LLM (Claude ou GPT) para gerar a
   resposta final, citando a fonte.

## Como rodar

```bash
pip install -r requirements.txt
cp .env.example .env
# edite o .env e cole UMA chave: ANTHROPIC_API_KEY ou OPENAI_API_KEY

python main.py
```

Sem nenhuma chave configurada, o projeto roda em **modo demo**: a busca (RAG)
funciona normalmente e mostra o prompt final que seria enviado ao modelo — útil
para testar e entender a pipeline sem gastar créditos de API.

## Estrutura

```
docs/                → base de conhecimento (anotações de estudo)
chunking.py          → ingestão + divisão em chunks
retrieval.py         → embeddings (TF-IDF) + busca por similaridade
generation.py        → prompt building + chamada ao LLM (Claude/OpenAI)
main.py              → CLI de chat
```

## Possíveis evoluções

- Trocar TF-IDF por embeddings neurais (OpenAI, Cohere ou sentence-transformers)
- Persistir o índice em um banco vetorial (Chroma, FAISS, pgvector)
- Adicionar avaliação automática das respostas (ex: comparar com gabarito)
- Interface web simples (Streamlit/Flask) no lugar do CLI
