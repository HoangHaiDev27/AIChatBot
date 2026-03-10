# Nơi Nạp Dữ Liệu và Cấu Hình
import os
from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import Qdrant
from app.core.configs import settings

def process_document():
    # Nạp tài liệu PDF từ thư mục ./data
    loader = DirectoryLoader('./data',glob="./*.pdf",loader_cls=PyPDFLoader)
    docs = loader.load()
    # Chia nhỏ tài liệu thành các đoạn nhỏ hơn để dễ dàng xử lý và lưu trữ trong vector database
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    splits = text_splitter.split_documents(docs)
    # Tạo embeddings cho các đoạn văn bản đã chia nhỏ và lưu chúng vào Qdrant vector database
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    Qdrant.from_documents(
        splits, embeddings,
        url=settings.VECTOR_DB_URL,
        collection_name=settings.COLLECTION_NAME
    )
    # Trả về số lượng đoạn văn bản đã được chia nhỏ và lưu trữ trong vector database
    return len(splits)