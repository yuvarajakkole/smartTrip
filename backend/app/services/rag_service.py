import chromadb
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains import ConversationalRetrievalChain
from langchain_community.vectorstores import Chroma
from langchain.memory import ConversationBufferWindowMemory
from app.core.config import settings
from typing import List, Tuple

_sessions: dict = {}

def get_chroma_client():
    return chromadb.HttpClient(host=settings.chroma_host, port=settings.chroma_port)

def get_vectorstore():
    embeddings = OpenAIEmbeddings(openai_api_key=settings.openai_api_key)
    client = get_chroma_client()
    return Chroma(
        client=client,
        collection_name=settings.chroma_collection,
        embedding_function=embeddings,
    )

def get_or_create_chain(session_id: str):
    if session_id not in _sessions:
        llm = ChatOpenAI(
            model=settings.openai_model,
            openai_api_key=settings.openai_api_key,
            temperature=0.7,
        )
        vectorstore = get_vectorstore()
        retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
        memory = ConversationBufferWindowMemory(
            k=settings.max_context_turns,
            memory_key="chat_history",
            return_messages=True,
            output_key="answer",
        )
        chain = ConversationalRetrievalChain.from_llm(
            llm=llm,
            retriever=retriever,
            memory=memory,
            return_source_documents=True,
        )
        _sessions[session_id] = chain
    return _sessions[session_id]

async def chat(session_id: str, message: str) -> Tuple[str, List[str]]:
    chain = get_or_create_chain(session_id)
    result = chain.invoke({"question": message})
    answer = result["answer"]
    sources = list({doc.metadata.get("source", "") for doc in result.get("source_documents", [])})
    return answer, sources

def ingest_documents(texts: List[str], metadatas: List[dict] = None):
    embeddings = OpenAIEmbeddings(openai_api_key=settings.openai_api_key)
    vectorstore = get_vectorstore()
    vectorstore.add_texts(texts=texts, metadatas=metadatas or [{}] * len(texts))
    return len(texts)
