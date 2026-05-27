from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


class VectorStore:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2",
            model_kwargs={"device": "cpu"},
        )
        self.db = Chroma(
            collection_name="rag_hf",
            persist_directory="chroma_db",
            embedding_function=self.embeddings,
        )

    def add_documents(self, documents: list) -> int:
        self.db.add_documents(documents)
        return len(documents)

    def search(self, query: str, k: int = 4) -> list:
        try:
            return self.db.similarity_search(query, k=k)
        except Exception:
            return []

    def document_count(self) -> int:
        try:
            return self.db._collection.count()
        except Exception:
            return 0
