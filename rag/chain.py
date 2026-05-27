import os

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI


PROMPT_TEMPLATE = """Você é um assistente inteligente. Responda sempre em português.

{context_section}

Histórico da conversa:
{history}

Pergunta: {question}

Resposta:"""

CONTEXT_WITH_DOCS = """Use o contexto dos documentos abaixo para embasar sua resposta quando relevante:

Contexto:
{context}"""

CONTEXT_NO_DOCS = "Nenhum documento foi carregado. Responda com base no seu conhecimento geral."


class RAGChain:
    def __init__(self, vector_store):
        self.vector_store = vector_store
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            google_api_key=os.environ.get("GOOGLE_API_KEY"),
            temperature=0.3,
        )
        self.parser = StrOutputParser()
        self.prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)

    def _build_inputs(self, question: str, history: list[dict]) -> dict:
        docs = self.vector_store.search(question)

        if docs:
            context_text = "\n\n".join(doc.page_content for doc in docs)
            context_section = CONTEXT_WITH_DOCS.format(context=context_text)
        else:
            context_section = CONTEXT_NO_DOCS

        history_text = (
            "\n".join(f"{m['role'].capitalize()}: {m['content']}" for m in history)
            if history
            else "Início da conversa."
        )

        return {"context_section": context_section, "history": history_text, "question": question}

    def run(self, question: str, history: list[dict]) -> str:
        chain = self.prompt | self.llm | self.parser
        return chain.invoke(self._build_inputs(question, history))

    def stream(self, question: str, history: list[dict]):
        chain = self.prompt | self.llm | self.parser
        yield from chain.stream(self._build_inputs(question, history))
