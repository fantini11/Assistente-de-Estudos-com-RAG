"""
retrieval.py
Responsável por gerar embeddings (vetores) dos chunks e buscar os mais
relevantes para uma pergunta, usando TF-IDF + similaridade de cosseno.

Usamos TF-IDF (em vez de uma API paga de embeddings) para que o pipeline de
RAG funcione localmente, sem custo e sem depender de internet/chave de API.
A mesma lógica se aplica trocando o vetorizador por embeddings neurais
(ex: OpenAI text-embedding-3-small) caso o projeto evolua.
"""

from dataclasses import dataclass

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from chunking import Chunk, build_chunks


@dataclass
class SearchResult:
    chunk: Chunk
    score: float


class RagIndex:
    def __init__(self, chunks: list[Chunk]):
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            strip_accents="unicode",
            ngram_range=(1, 2),  # unigramas e bigramas ajudam em textos curtos
        )
        texts = [c.text for c in chunks]
        self.matrix = self.vectorizer.fit_transform(texts)

    def search(self, query: str, top_k: int = 3) -> list[SearchResult]:
        query_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vec, self.matrix).flatten()

        ranked = sorted(
            zip(self.chunks, scores), key=lambda x: x[1], reverse=True
        )
        return [
            SearchResult(chunk=chunk, score=float(score))
            for chunk, score in ranked[:top_k]
            if score > 0
        ]


def build_index(docs_dir: str = "docs") -> RagIndex:
    chunks = build_chunks(docs_dir)
    return RagIndex(chunks)


if __name__ == "__main__":
    index = build_index("docs")
    pergunta = "Como o SMOTE ajuda em detecção de fraude?"
    resultados = index.search(pergunta, top_k=3)

    print(f"Pergunta: {pergunta}\n")
    for r in resultados:
        print(f"[score={r.score:.3f}] {r.chunk.id}")
        print(r.chunk.text[:200], "...\n")
