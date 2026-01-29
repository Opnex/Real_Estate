import { useState } from "react";

export default function ChatInput({ onSend, loading }) {
    const [text, setText] = useState("");

    const handleSubmit = (e) => {
        e.preventDefault();
        if (text.trim() && !loading) {
            onSend(text);
            setText("");
        }
    };

    return (
        <form onSubmit={handleSubmit} style={{ position: 'relative', width: '100%' }}>
            <input
                type="text"
                value={text}
                onChange={(e) => setText(e.target.value)}
                placeholder="Ask AI (e.g., 'Find a house in Lagos under 50M')..."
                style={{
                    width: '100%',
                    padding: '16px 60px 16px 24px',
                    borderRadius: '50px',
                    border: '1px solid var(--glass-border)',
                    background: 'rgba(15, 23, 42, 0.6)',
                    backdropFilter: 'blur(10px)',
                    color: 'var(--text-primary)',
                    fontSize: '1rem',
                    outline: 'none',
                    boxShadow: '0 4px 20px rgba(0,0,0,0.2)'
                }}
                disabled={loading}
            />
            <button
                type="submit"
                disabled={loading}
                style={{
                    position: 'absolute',
                    right: '8px',
                    top: '50%',
                    transform: 'translateY(-50%)',
                    background: 'var(--accent)',
                    border: 'none',
                    color: 'white',
                    width: '40px',
                    height: '40px',
                    borderRadius: '50%',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    cursor: loading ? 'not-allowed' : 'pointer',
                    transition: 'transform 0.2s',
                }}
                onMouseOver={(e) => !loading && (e.currentTarget.style.transform = 'translateY(-50%) scale(1.1)')}
                onMouseOut={(e) => !loading && (e.currentTarget.style.transform = 'translateY(-50%) scale(1.0)')}
            >
                {loading ? (
                    <span style={{ animation: 'spin 1s linear infinite' }}>⟳</span>
                ) : (
                    <span>➜</span>
                )}
            </button>
            <style>{`
        @keyframes spin { 100% { transform: rotate(360deg); } }
      `}</style>
        </form>
    );
}
