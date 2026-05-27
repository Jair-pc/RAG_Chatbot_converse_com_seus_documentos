import uuid

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from rag.chain import RAGChain
from rag.document_loader import load_document
from rag.memory import ConversationMemory
from rag.vector_store import VectorStore

st.set_page_config(
    page_title="RAG Chatbot",
    page_icon=":material/auto_stories:",
    layout="centered",
)

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "messages" not in st.session_state:
    st.session_state.messages = []

@st.cache_resource
def get_resources():
    vs = VectorStore()
    mem = ConversationMemory()
    chain = RAGChain(vs)
    return vs, mem, chain

vector_store, memory, chain = get_resources()

with st.sidebar:
    st.markdown(":material/auto_stories: **Base de documentos**")
    doc_count = vector_store.document_count()
    if doc_count > 0:
        st.badge(f"{doc_count} trechos indexados", icon=":material/database:", color="green")
    else:
        st.caption(":material/info: Nenhum documento carregado.")

    st.space("small")

    uploaded_file = st.file_uploader(
        "Carregar documento",
        type=["pdf", "txt"],
        help="Envie um PDF ou TXT para consulta",
    )
    if uploaded_file:
        with st.spinner("Processando..."):
            chunks = load_document(uploaded_file)
            vector_store.add_documents(chunks)
        st.toast(f"'{uploaded_file.name}' indexado com {len(chunks)} trechos.", icon=":material/check_circle:")
        st.rerun()

    st.space("medium")
    st.markdown(":material/chat: **Sessão**")
    st.caption(f"`{st.session_state.session_id[:8]}...`")
    if st.button(":material/refresh: Nova conversa", width="stretch"):
        st.session_state.session_id = str(uuid.uuid4())
        st.session_state.messages = []
        st.rerun()

st.title("Chatbot RAG", text_alignment="center")
st.caption("Faça perguntas sobre seus documentos ou converse livremente.", text_alignment="center")
st.space("small")

if not st.session_state.messages:
    st.info(
        "Carregue um documento na barra lateral e comece a perguntar.",
        icon=":material/lightbulb:",
    )

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Digite sua pergunta..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    history = memory.get_history(st.session_state.session_id)

    with st.chat_message("assistant"):
        response = st.write_stream(chain.stream(prompt, history))

    st.session_state.messages.append({"role": "assistant", "content": response})
    memory.save(st.session_state.session_id, "user", prompt)
    memory.save(st.session_state.session_id, "assistant", response)
