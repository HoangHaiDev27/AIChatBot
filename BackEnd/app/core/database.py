from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os
from app.core.configs import settings
# Url kết với Database
DATABASEURL = os.getenv("DATABASE_URL", "postgresql://postgres:pass@db:5432/postgres")
# khởi tạo engine   
engine = create_engine(settings.DATABASE_URL)
# khởi tạo session local
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# khởi tạo base . Base sẽ được sử dụng để định nghĩa các model
# Để SQLchemy biết rằng các model sẽ được định nghĩa dựa trên Base này và nó là 1 bảng trong database
Base = declarative_base()
# Định nghĩa model ChatMessage, đại diện cho bảng chat_messages trong database
class ChatMessage(Base):    
    __tablename__ = "chat_messages"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    message = Column(String, index=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
# Hàm khởi tạo database, sẽ tạo tất cả các bảng được định nghĩa trong Base nếu chúng chưa tồn tại
def init_db():
    Base.metadata.create_all(bind=engine)