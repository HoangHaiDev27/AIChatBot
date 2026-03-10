# Nơi giám sát và xử lý các truy vấn từ người dùng
import os
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_qdrant import Qdrant
from qdrant_client import QdrantClient
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from app.core.database import SessionLocal, ChatMessage
from app.core.configs import settings

def get_rag_chain():
    # 1. Kết nối với Qdrant vector database
    client = QdrantClient(url=settings.VECTOR_DB_URL)
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    vector_store = Qdrant(client=client, collection_name="enterprise_knowledge", embeddings=embeddings)
    # 2. Thiết lập prompt cho hệ thống 
    system_prompt = "Dựa vào ngữ cảnh: {context}. Trả lời câu hỏi: {input}"
    prompt = ChatPromptTemplate.from_messages([("system", system_prompt), ("human", "{input}")])
    # 3. Cấu hình LLM 
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
    # 4. Tạo chuỗi xử lí 
    # nhồi tài liệu và câu hỏi vào prompt để llm trả lời câu hỏi 
    combine_docs_chain = create_stuff_documents_chain(llm=llm, prompt=prompt)

    return create_retrieval_chain(vector_store.as_retriever(), combine_docs_chain)

def save_message(session_id, role,conten) :
    # Tạo 1 session chat  connect với Database
    db = SessionLocal()
    try:
        # Tạo record mới 
        message = ChatMessage(user_id=session_id, message=conten)
        db.add(message)
        db.commit()
    finally:
        db.close()
