"""
chunking.py
Responsável por carregar os documentos da pasta docs/ e dividi-los em pedaços
menores (chunks), etapa essencial de qualquer pipeline de RAG.
"""

import os
import re
from dataclasses import dataclass


@dataclass
class Chunk:
    id: str
    source: str
    text: str


def load_documents(docs_dir: str) -> list[tuple[str, str]]:
    """Carrega todos os arquivos .md/.txt da pasta e retorna (nome_arquivo, conteudo)."""
    documents = []
    for filename in sorted(os.listdir(docs_dir)):
        if filename.endswith((".md", ".txt")):
            path = os.path.join(docs_dir, filename)
            with open(path, "r", encoding="utf-8") as f:
                documents.append((filename, f.read()))
    return documents


def split_into_chunks(text: str, max_chars: int = 600, overlap: int = 100) -> list[str]:
    """
    Divide o texto em chunks por parágrafo, respeitando um tamanho máximo de
    caracteres e mantendo uma sobreposição (overlap) entre chunks consecutivos
    para não perder contexto nas bordas.
    """
    # separa por seções markdown (##) e depois por parágrafos
    paragraphs = re.split(r"\n\s*\n", text.strip())

    chunks = []
    current = ""

    for para in paragraphs:
        para = para.strip()
        if not para:
            continue

        if len(current) + len(para) <= max_chars:
            current = f"{current}\n\n{para}".strip()
        else:
            if current:
                chunks.append(current)
            # inicia novo chunk, aproveitando overlap do fim do chunk anterior
            tail = current[-overlap:] if current else ""
            current = f"{tail}\n\n{para}".strip()

    if current:
        chunks.append(current)

    return chunks


def build_chunks(docs_dir: str) -> list[Chunk]:
    """Pipeline completo: carrega documentos e retorna todos os chunks numerados."""
    all_chunks: list[Chunk] = []
    for filename, content in load_documents(docs_dir):
        pieces = split_into_chunks(content)
        for i, piece in enumerate(pieces):
            all_chunks.append(
                Chunk(id=f"{filename}::chunk{i}", source=filename, text=piece)
            )
    return all_chunks


if __name__ == "__main__":
    chunks = build_chunks("docs")
    print(f"{len(chunks)} chunks gerados a partir de docs/\n")
    for c in chunks[:3]:
        print(f"--- {c.id} ---")
        print(c.text[:200], "...\n")
