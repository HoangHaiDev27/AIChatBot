# Enterprise AI Assistant

Enterprise AI Assistant là một hệ thống Chatbot trí tuệ nhân tạo được thiết kế chuyên biệt cho doanh nghiệp. Hệ thống cho phép nạp kho tài liệu nội bộ (PDFs, báo cáo) và đặt câu hỏi, AI sẽ phân tích và trả lời chính xác dựa trên kiến trúc RAG tiên tiến, đảm bảo dữ liệu luôn bám sát thực tế.

🚀 Features

📚 Xử lý kiến thức RAG: Tự động trích xuất và nhúng dữ liệu từ file PDF.
💬 Giao diện Chatbot: Phản hồi streaming văn bản theo thời gian thực (như ChatGPT).
🧠 Core AI mạnh mẽ: Tích hợp GPT-3.5 và mô hình text-embedding của OpenAI.
🔍 Tìm kiếm ngữ nghĩa (Semantic Search): Tốc độ cao với cơ sở dữ liệu Vector Qdrant.
💾 Lưu trữ lịch sử: Quản lý phiên trò chuyện và lưu trữ tin nhắn người dùng.
📊 Theo dõi & Giám sát: Tích hợp Langfuse để theo dõi chi phí token và độ chính xác của AI.
🐳 Triển khai nhanh: Toàn bộ cấu trúc được đóng gói triển khai chỉ trong 1-click bằng Docker.

🛠️ Công nghệ sử dụng

| Layer | Stack |
| --- | --- |
| Frontend | ReactJS, TypeScript, Vite, Vanilla CSS, React-Markdown |
| Backend | Python, FastAPI, LangChain |
| Database | PostgreSQL (Lịch sử Chat), SQLAlchemy |
| Vector DB | Qdrant (Lưu trữ Embeddings của tài liệu) |
| Core AI | OpenAI API (gpt-3.5-turbo, text-embedding-3-small) |
| DevOps & Observability | Docker, Docker Compose, Nginx, Langfuse |

⚙️ Hướng dẫn cài đặt & chạy

1. Clone repository

```bash
git clone https://github.com/hoanghaideal/AIChatBot.git 
cd AIChatBot
```

2. Cấu hình biến môi trường

Tạo một file `.env` trong thư mục `BackEnd/` với các thông tin hệ thống và API key:
```env
OPENAI_API_KEY=sk-proj-YOUR_API_KEY
DATABASE_URL=postgresql://postgres:pass@db:5432/postgres
VECTOR_DB_URL=http://vector-db:6333
LANGFUSE_PUBLIC_KEY=pk-lf-YOUR_PUBLIC_KEY
LANGFUSE_SECRET_KEY=sk-lf-YOUR_SECRET_KEY
LANGFUSE_HOST=https://us.cloud.langfuse.com
```

3. Khởi chạy Cụm Backend (Docker)

Chạy lệnh sau ở thư mục gốc chứa file `docker-compose.yml` để tạo database và bật server AI (cổng 8000):
```bash
docker compose up -d --build
```

4. Nạp dữ liệu mồi (PDF)

Cung cấp các file PDF vào thư mục `BackEnd/data/`. Sau đó gọi Endpoint API sau để AI quét và học dữ liệu đưa vào kho Vector:
```bash
curl -X POST http://localhost:8000/ingest
```

5. Chạy ứng dụng Frontend

Mở một cửa sổ Terminal khác, truy cập thư mục của Frontend để khởi chạy giao diện web:
```bash
cd FrontEnd
npm install
npm run dev
```
Trang web sẽ chạy tại `http://localhost:5173/`.

🔐 Ghi chú bảo mật

Mọi thông tin nhạy cảm như `OPENAI_API_KEY` và `LANGFUSE_SECRET_KEY` phải được bảo mật nghiêm ngặt trong file `.env`. ❌ Tuyệt đối không được commit file `.env` này lên GitHub dưới bất kỳ hình thức nào.

🤝 Đóng góp

Pull request luôn được chào đón. Vui lòng mở issue nếu bạn muốn thảo luận về tính năng mới hay phát hiện bug.