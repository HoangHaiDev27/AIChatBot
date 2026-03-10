# Nơi chứa các endpoint API của ứng dụng
from fastapi import APIRouter, BackgroundTasks
from fastapi.responses import StreamingResponse
from app.core.query import get_rag_chain, save_message
from app.core.injection import process_document
from langfuse.callback import CallbackHandler

# Khởi tạo router để định nghĩa các endpoint API
router = APIRouter()
# Endpoint để xử lý việc nạp tài liệu vào hệ thống : sessionId : phiên đăng nhâp, query : câu hỏi của người dùng
@router.post("/chat/{session_id}")
async def chat(session_id: int,query : str):
    # Tạo "chuỗi xử lí" để trả lời câu hỏi dựa trên ngữ cảnh được lưu trữ trong vector database
    chain = get_rag_chain()
    # Khởi tạo callbackhandler để theo dõi quá trình trả lời của hệ thống
    handler = CallbackHandler()
    # Lưu câu hỏi của người dùng vào database
    save_message(session_id, "human", query)
    # Tạo một generator để trả về câu trả lời của hệ thống theo từng phần (streaming response)
    async def generate():
        full_response = ""
        # Sử dụng chuỗi xử lí để trả lời câu hỏi, đồng thời theo dõi quá trình trả lời thông qua callback handler
        async for chunck in chain.astream({"input":query}, config = {"callbacks": [handler]}):
            if "answer" in chunck:
                word = chunck["answer"]
                full_response += word
                # Gửi từng phần của câu trả lời về client ngay khi chúng được tạo ra, thay vì chờ đợi toàn bộ câu trả lời hoàn chỉnh
                yield word
        
        # Lưu câu trả lời của hệ thống vào database sau khi HOÀN THÀNH sinh text
        save_message(session_id, "ai", full_response)

    # Trả về câu trả lời bằng StreamingResponse ở endpoint chính
    return StreamingResponse(generate(), media_type="text/event-stream")
# Endpoint để xử lý việc nạp tài liệu vào hệ thống
@router.post("/ingest")
async def start_ingestion():
    from app.core.injection import process_document
    # Gọi cái hàm nạp PDF ở file core của bạn
    chunks_saved = process_document()
    return {
        "message": f"Ingestion Complete. Saved {chunks_saved} chunks to Vector Database."
    }

            
