"""
generation.py
Camada responsável por montar o prompt com o contexto recuperado (RAG) e
chamar a API de um LLM (OpenAI ou Anthropic) para gerar a resposta final.

Basta definir UMA das variáveis de ambiente abaixo (em um arquivo .env,
por exemplo) para escolher qual provedor usar:

    OPENAI_API_KEY=sk-...
    ou
    ANTHROPIC_API_KEY=sk-ant-...
"""

import os

from retrieval import SearchResult

SYSTEM_PROMPT = (
    "Você é um assistente de estudos. Responda à pergunta do usuário "
    "usando APENAS as informações do CONTEXTO fornecido abaixo. "
    "Se o contexto não tiver a resposta, diga que não encontrou essa "
    "informação nas suas anotações, em vez de inventar."
)


def build_prompt(question: str, results: list[SearchResult]) -> str:
    context = "\n\n---\n\n".join(
        f"[Fonte: {r.chunk.source}]\n{r.chunk.text}" for r in results
    )
    return (
        f"CONTEXTO:\n{context}\n\n"
        f"PERGUNTA: {question}\n\n"
        f"Responda de forma clara e cite de qual arquivo veio a informação."
    )


def generate_answer(question: str, results: list[SearchResult]) -> str:
    if not results:
        return "Não encontrei nada relevante nas anotações para essa pergunta."

    prompt = build_prompt(question, results)

    if os.getenv("ANTHROPIC_API_KEY"):
        return _generate_anthropic(prompt)
    elif os.getenv("OPENAI_API_KEY"):
        return _generate_openai(prompt)
    else:
        # Modo demo: sem chave configurada, mostra o prompt que seria enviado
        return (
            "[MODO DEMO — nenhuma API key configurada]\n\n"
            "O prompt abaixo seria enviado ao LLM:\n\n" + prompt
        )


def _generate_anthropic(prompt: str) -> str:
    import anthropic

    client = anthropic.Anthropic()
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=500,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text


def _generate_openai(prompt: str) -> str:
    from openai import OpenAI

    client = OpenAI()
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        max_tokens=500,
    )
    return response.choices[0].message.content
