"""
main.py
CLI simples para conversar com o assistente RAG.

Uso:
    python main.py
    (depois, digite perguntas sobre os documentos em docs/)
"""

from dotenv import load_dotenv

from generation import generate_answer
from retrieval import build_index

load_dotenv()  # carrega variáveis do arquivo .env, se existir


def main():
    print("Construindo índice a partir de docs/ ...")
    index = build_index("docs")
    print(f"Índice pronto ({len(index.chunks)} chunks). Digite 'sair' para encerrar.\n")

    while True:
        question = input("Pergunta> ").strip()
        if question.lower() in ("sair", "exit", "quit"):
            break
        if not question:
            continue

        results = index.search(question, top_k=3)

        print("\n--- Chunks recuperados ---")
        for r in results:
            print(f"  [{r.score:.3f}] {r.chunk.id}")

        answer = generate_answer(question, results)
        print("\n--- Resposta ---")
        print(answer)
        print()


if __name__ == "__main__":
    main()
