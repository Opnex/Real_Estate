import { useState, useRef, useEffect } from "react";
import ChatMessage from "./ChatMessage";
import ChatInput from "./ChatInput";
import { askPropertyAI } from "../../api/propertyApi";

export default function PropertyChatWindow({ propertyId, propertyTitle }) {
    const [messages, setMessages] = useState([
        {
            role: 'ai',
            content: `Hello! I can answer questions specifically about "${propertyTitle}". What would you like to know?`
        }
    ]);
    const [loading, setLoading] = useState(false);
    const bottomRef = useRef(null);

    useEffect(() => {
        bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, [messages]);

    const handleSend = async (text) => {
        const newMessages = [...messages, { role: 'user', content: text }];
        setMessages(newMessages);
        setLoading(true);

        try {
            const res = await askPropertyAI(propertyId, text);
            const aiMsg = {
                role: 'ai',
                content: res.data.answer,
            };
            setMessages(prev => [...prev, aiMsg]);
        } catch (err) {
            console.error(err);
            setMessages(prev => [...prev, { role: 'ai', content: "Sorry, I can't reach the server right now." }]);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div style={{
            display: 'flex',
            flexDirection: 'column',
            height: '100%',
            width: '100%',
            background: 'rgba(15, 23, 42, 0.4)',
            borderRadius: '16px',
            border: '1px solid rgba(255,255,255,0.05)',
            padding: '16px',
            position: 'relative'
        }}>
            <div style={{
                flex: 1,
                overflowY: 'auto',
                paddingRight: '10px',
                marginBottom: '16px',
                scrollbarWidth: 'thin'
            }}>
                {messages.map((m, i) => (
                    <ChatMessage key={i} message={m} />
                ))}
                {loading && (
                    <div style={{ color: 'var(--text-secondary)', padding: '10px', fontStyle: 'italic' }}>
                        AI is checking documents...
                    </div>
                )}
                <div ref={bottomRef} />
            </div>
            <ChatInput onSend={handleSend} loading={loading} />
        </div>
    );
}
