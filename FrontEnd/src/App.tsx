import { useState, useRef, useEffect } from 'react'
import { Send, Bot, User, Loader2 } from 'lucide-react'
import ReactMarkdown from 'react-markdown'
import './App.css'

interface Message {
  id: string;
  type: 'bot' | 'user';
  content: string;
  isStreaming?: boolean;
}

function App() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: "1",
      type: "bot",
      content: "Xin chào! Mình là trợ lý AI nội bộ. Mình có thể giúp gì cho bạn với kho tài liệu của doanh nghiệp?"
    }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  
  // Random session ID for testing
  const sessionId = useRef(Math.floor(Math.random() * 10000).toString());

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const userQuery = input.trim();
    setInput('');
    setIsLoading(true);

    const userMessage: Message = {
      id: Date.now().toString(),
      type: 'user',
      content: userQuery,
    };

    setMessages(prev => [...prev, userMessage]);

    const botMessageId = (Date.now() + 1).toString();
    
    // Add an empty bot message that we will stream into
    setMessages(prev => [...prev, {
      id: botMessageId,
      type: 'bot',
      content: '',
      isStreaming: true
    }]);

    try {
      // The vite proxy in vite.config.ts will redirect /api -> localhost:8000
      const response = await fetch(`/api/chat/${sessionId.current}?query=${encodeURIComponent(userQuery)}`, {
        method: 'POST',
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const reader = response.body?.getReader();
      const decoder = new TextDecoder('utf-8');

      if (!reader) {
        throw new Error('No readable stream available');
      }

      let done = false;
      let streamedResponse = '';

      while (!done) {
        const { value, done: streamDone } = await reader.read();
        done = streamDone;
        if (value) {
          const chunk = decoder.decode(value, { stream: true });
          streamedResponse += chunk;
          
          setMessages(prev => {
            const mapped = prev.map(msg => {
              if (msg.id === botMessageId) {
                return { ...msg, content: streamedResponse };
              }
              return msg;
            });
            return mapped;
          });
        }
      }

      // finish streaming
      setMessages(prev => prev.map(msg => 
        msg.id === botMessageId ? { ...msg, isStreaming: false } : msg
      ));

    } catch (error) {
      console.error('Error during chat:', error);
      setMessages(prev => prev.map(msg => 
        msg.id === botMessageId 
          ? { ...msg, content: "Xin lỗi, đã xảy ra lỗi kết nối đến máy chủ. Bạn thử lại nhé!", isStreaming: false } 
          : msg
      ));
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="header">
        <Bot size={28} color="var(--accent)" />
        <h1>Enterprise AI</h1>
      </header>

      <div className="chat-area">
        {messages.map((msg) => (
          <div key={msg.id} className={`message-wrapper ${msg.type}`}>
            <div className="message-header">
              {msg.type === 'bot' ? (
                <><Bot size={14} /> AI Assistant</>
              ) : (
                <>Bạn <User size={14} /></>
              )}
            </div>
            
            {msg.isStreaming && !msg.content ? (
              <div className="typing-indicator">
                <div className="typing-dot"></div>
                <div className="typing-dot"></div>
                <div className="typing-dot"></div>
              </div>
            ) : (
              <div className="message-bubble">
                <ReactMarkdown>{msg.content}</ReactMarkdown>
                {msg.isStreaming && <span style={{display: 'inline-block', width: '8px', height: '14px', background: 'var(--accent)', marginLeft: '4px', animation: 'blink 1s infinite'}} />}
              </div>
            )}
            
          </div>
        ))}
        <div ref={messagesEndRef} />
      </div>

      <div className="input-area">
        <form onSubmit={handleSubmit} className="input-container">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Đặt câu hỏi về tài liệu lưu trữ..."
            className="chat-input"
            disabled={isLoading}
          />
          <button 
            type="submit" 
            className="send-button"
            disabled={!input.trim() || isLoading}
          >
            {isLoading ? <Loader2 size={18} className="animate-spin" style={{animation: 'spin 1s linear infinite'}}/> : <Send size={18} />}
          </button>
        </form>
      </div>
    </div>
  )
}

export default App
