import PropertyCard from "../PropertyCard";

export default function ChatMessage({ message }) {
    const isUser = message.role === "user";

    return (
        <div style={{
            display: "flex",
            justifyContent: isUser ? "flex-end" : "flex-start",
            marginBottom: "20px",
            animation: "fadeIn 0.3s ease"
        }}>
            <div style={{
                maxWidth: "90%",
                display: "flex",
                flexDirection: "column",
                alignItems: isUser ? "flex-end" : "flex-start",
            }}>
                <div style={{
                    background: isUser ? "var(--accent)" : "rgba(255, 255, 255, 0.1)",
                    color: "var(--text-primary)",
                    padding: "16px 20px",
                    borderRadius: "16px",
                    borderTopRightRadius: isUser ? "4px" : "16px",
                    borderTopLeftRadius: isUser ? "16px" : "4px",
                    boxShadow: "0 4px 15px rgba(0,0,0,0.1)",
                    backdropFilter: "blur(10px)",
                    fontSize: "1rem",
                    lineHeight: "1.5"
                }}>
                    {message.content}
                </div>

                {message.properties && message.properties.length > 0 && (
                    <div style={{
                        display: "grid",
                        gridTemplateColumns: "repeat(auto-fit, minmax(280px, 1fr))",
                        gap: "16px",
                        marginTop: "16px",
                        width: "100%"
                    }}>
                        {message.properties.map((p) => (
                            <div key={p.id} style={{ height: '350px' }}>
                                <PropertyCard property={p} />
                            </div>
                        ))}
                    </div>
                )}
            </div>
            <style>{`
        @keyframes fadeIn {
          from { opacity: 0; transform: translateY(10px); }
          to { opacity: 1; transform: translateY(0); }
        }
      `}</style>
        </div>
    );
}
