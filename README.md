# 🤖 RAG Chatbot — Converse com seus Documentos

> Um chatbot inteligente que lê seus arquivos PDF ou TXT e responde perguntas sobre eles usando Inteligência Artificial.

---

## O que esse projeto faz?

Imagine que você tem um documento enorme — um contrato, um livro, um manual técnico — e quer tirar dúvidas sobre ele sem precisar ler tudo. É exatamente isso que esse chatbot faz:

1. **Você envia um arquivo** (PDF ou TXT)
2. **O sistema lê e "aprende"** o conteúdo do documento
3. **Você faz perguntas** em português
4. **A IA responde** com base no que está escrito no documento

Isso se chama **RAG** — sigla em inglês para *Retrieval-Augmented Generation* (Geração com Recuperação de Informações). Em vez de a IA inventar respostas, ela busca trechos reais do seu documento antes de responder.

---

## Como funciona por dentro? (Arquitetura)

Veja o caminho que uma pergunta percorre desde o momento em que você digita até receber a resposta:

```
Você digita uma pergunta
        │
        ▼
┌─────────────────────┐
│   Interface Web     │  ← Streamlit (app.py)
│   (navegador)       │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  Busca no ChromaDB  │  ← Converte a pergunta em vetor e
│  (Vector Store)     │    busca os trechos mais parecidos
└────────┬────────────┘
         │  Trechos relevantes do documento
         ▼
┌─────────────────────┐
│   Gemini 1.5 Flash  │  ← LLM da Google: recebe a pergunta
│   (Google AI)       │    + os trechos + o histórico e gera
└────────┬────────────┘    a resposta em português
         │
         ▼
┌─────────────────────┐
│  Histórico (SQLite) │  ← Salva a conversa para lembrar
│  rag_llm.db         │    o contexto das mensagens anteriores
└─────────────────────┘
```

### Componentes principais

| Componente | Para que serve | Tecnologia |
|---|---|---|
| **Interface** | Tela do chatbot no navegador | Streamlit |
| **Embeddings** | Transforma texto em vetores numéricos | HuggingFace `all-MiniLM-L6-v2` |
| **Banco de vetores** | Guarda e busca os trechos do documento | ChromaDB |
| **LLM** | Gera as respostas em linguagem natural | Google Gemini 1.5 Flash |
| **Memória** | Lembra o histórico da conversa | SQLite + SQLAlchemy |
| **Leitor de docs** | Lê PDFs e TXTs e os divide em pedaços | LangChain + PyPDF |

---

## O que é um "vetor"? (Explicação simples)

Pense assim: computadores não entendem palavras, eles entendem números. Um **vetor** é uma lista de números que representa o **significado** de um texto.

- `"O gato dormiu"` → `[0.12, -0.87, 0.34, ...]`
- `"O felino estava sonolento"` → `[0.11, -0.85, 0.31, ...]`

Esses dois vetores são muito parecidos porque as frases têm o mesmo significado. O ChromaDB usa isso para encontrar os trechos do documento mais relevantes para a sua pergunta.

---

## Estrutura de arquivos do projeto

```
RAG_LLM-main/
│
├── app.py                  # Ponto de entrada — a tela do chatbot
├── myapp.py                # Versão alternativa com agente SQL
├── connect_database.py     # Conexão com o banco SQLite
├── database.py             # Funções auxiliares do banco
├── requirements.txt        # Lista de bibliotecas necessárias
├── run.bat                 # Atalho para rodar no Windows
│
├── rag/                    # Pasta com toda a lógica de IA
│   ├── __init__.py
│   ├── chain.py            # Pipeline: pergunta → contexto → resposta
│   ├── document_loader.py  # Lê PDFs/TXTs e divide em pedaços
│   ├── memory.py           # Salva e busca o histórico da conversa
│   └── vector_store.py     # Gerencia o ChromaDB (vetores)
│
├── chroma_db/              # Banco de vetores (criado automaticamente)
├── rag_llm.db              # Banco SQLite com histórico (criado automaticamente)
│
└── .streamlit/
    ├── config.toml         # Tema e configurações visuais do app
    └── secrets.toml        # Chaves e senhas (NÃO enviar ao GitHub!)
```

---

## Pré-requisitos

Antes de começar, você vai precisar ter instalado:

- [Python 3.10 ou superior](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads)
- Uma **chave de API do Google Gemini** (gratuita)

---

## Passo a passo para rodar o projeto

### 1. Clone o repositório

Abra o terminal (Prompt de Comando ou PowerShell) e rode:

```bash
git clone https://github.com/SEU-USUARIO/RAG_LLM-main.git
cd RAG_LLM-main
```

### 2. Crie um ambiente virtual

O ambiente virtual isola as bibliotecas desse projeto para não misturar com outros projetos do seu computador.

```bash
python -m venv venv
```

Ative o ambiente virtual:

- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```

Você vai ver `(venv)` aparecer no começo da linha do terminal — isso significa que está ativo.

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

Isso vai baixar todas as bibliotecas listadas no `requirements.txt`. Pode demorar alguns minutos.

### 4. Configure a chave da API do Google

#### Como obter a chave gratuita:
1. Acesse [https://aistudio.google.com/](https://aistudio.google.com/)
2. Faça login com sua conta Google
3. Clique em **"Get API Key"**
4. Copie a chave gerada

#### Como configurar no projeto:

Crie um arquivo chamado `.env` na raiz do projeto (mesma pasta do `app.py`):

```env
GOOGLE_API_KEY=sua_chave_aqui
URL_DATABASE=sqlite:///rag_llm.db
```

> ⚠️ **Importante:** Nunca envie o arquivo `.env` ao GitHub. Ele contém sua chave secreta. Adicione `.env` ao seu `.gitignore`.

### 5. Rode o chatbot

```bash
venv\Scripts\streamlit run app.py
```

O terminal vai mostrar algo assim:

```
  You can now view your Streamlit app in your browser.
  Local URL: http://localhost:8501
```

Abra o navegador e acesse **http://localhost:8501** 🎉

---

## Como usar o chatbot

1. **Carregue um documento** na barra lateral esquerda clicando em "Carregar documento"
2. Aguarde a confirmação (o documento será dividido em pedaços e indexado)
3. **Digite sua pergunta** na caixa de texto na parte inferior
4. A resposta vai aparecer em tempo real, palavra por palavra
5. Para começar uma nova conversa, clique em **"Nova conversa"**

---

## Fluxo detalhado ao carregar um documento

Quando você sobe um PDF, isso acontece por baixo dos panos:

```
PDF enviado
    │
    ▼
PyPDFLoader lê o arquivo
    │
    ▼
RecursiveCharacterTextSplitter divide em pedaços
de 1000 caracteres com 200 de sobreposição
    │
    ▼
HuggingFace converte cada pedaço em vetor numérico
(modelo all-MiniLM-L6-v2, roda 100% localmente)
    │
    ▼
ChromaDB salva os vetores na pasta chroma_db/
```

> Na **primeira** vez que o app rodar, o modelo HuggingFace (~90MB) será baixado automaticamente e ficará em cache. As próximas vezes serão instantâneas.

---

## Tecnologias utilizadas

| Tecnologia | Versão | Para que serve |
|---|---|---|
| Python | 3.10+ | Linguagem principal |
| Streamlit | 1.57 | Interface web interativa |
| LangChain | 1.3 | Orquestração do pipeline de IA |
| ChromaDB | 1.5 | Banco de dados vetorial |
| Google Gemini | 1.5 Flash | Modelo de linguagem (LLM) |
| HuggingFace Sentence Transformers | — | Geração de embeddings local |
| SQLAlchemy | 2.0 | ORM para o banco de dados |
| SQLite | — | Banco de dados do histórico |
| PyPDF | 6.x | Leitura de arquivos PDF |
| python-dotenv | 1.x | Leitura de variáveis de ambiente |

---

## Perguntas frequentes

**O chatbot inventa respostas?**
Não para o conteúdo do documento. O RAG força a IA a basear as respostas nos trechos reais do arquivo. Para perguntas fora do documento, ele usa o conhecimento geral do Gemini.

**Funciona sem internet?**
Parcialmente. Os embeddings (HuggingFace) rodam localmente sem internet. Mas o Gemini precisa de conexão para gerar as respostas.

**Posso usar vários documentos ao mesmo tempo?**
Sim! Carregue quantos arquivos quiser. O ChromaDB indexa todos e busca nos trechos mais relevantes para cada pergunta.

**O histórico da conversa é salvo?**
Sim, cada sessão é salva no arquivo `rag_llm.db`. Ao iniciar uma nova conversa, uma nova sessão é criada com ID único.

**Posso usar outro modelo de IA além do Gemini?**
Sim. O arquivo `rag/chain.py` usa o LangChain, que suporta OpenAI, Anthropic, Ollama (local) e outros. Basta trocar o objeto `ChatGoogleGenerativeAI`.

---

## Variáveis de ambiente

| Variável | Obrigatória | Descrição |
|---|---|---|
| `GOOGLE_API_KEY` | Sim | Chave da API do Google Gemini |
| `URL_DATABASE` | Sim | URL do banco SQLite (ex: `sqlite:///rag_llm.db`) |

---

## Contribuindo

1. Faça um fork do projeto
2. Crie uma branch para sua feature: `git checkout -b minha-feature`
3. Faça suas alterações e commite: `git commit -m "Adiciona minha feature"`
4. Envie para o GitHub: `git push origin minha-feature`
5. Abra um Pull Request

---

## Licença

Este projeto está sob a licença MIT. Você pode usar, modificar e distribuir livremente, desde que mantenha os créditos.

---

*Feito com LangChain, Streamlit e Google Gemini*
