import { useEffect, useState } from "react";
import { getProperties } from "../api/propertyApi";
import PropertyCard from "../components/PropertyCard";
import ChatWindow from "../components/AIChat/ChatWindow";

export default function Home() {
  const [properties, setProperties] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getProperties()
      .then((res) => setProperties(res.data))
      .catch((err) => console.error(err))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div style={{ minHeight: '100vh', paddingBottom: '50px' }}>

      {/* Hero Section */}
      <section style={{
        height: '60vh',
        background: 'linear-gradient(135deg, #0f172a 0%, #312e81 100%)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        textAlign: 'center',
        padding: '0 20px',
        position: 'relative',
        overflow: 'hidden'
      }}>
        <div style={{
          position: 'absolute', top: 0, left: 0, right: 0, bottom: 0,
          background: 'radial-gradient(circle at center, transparent 0%, #0f172a 100%)'
        }} />

        <div style={{ position: 'relative', zIndex: 10, maxWidth: '800px' }}>
          <h1 style={{
            fontSize: '3.5rem',
            marginBottom: '20px',
            background: 'linear-gradient(to right, #fff, #94a3b8)',
            WebkitBackgroundClip: 'text',
            WebkitTextFillColor: 'transparent'
          }}>
            Find Your Dream Property with AI
          </h1>
          <p style={{ fontSize: '1.2rem', color: '#cbd5e1', marginBottom: '40px' }}>
            Explore the best real estate options in Lagos, Abeokuta, and beyond.
            Chat with our intelligent assistant to find exactly what you need.
          </p>
          <button
            onClick={() => document.getElementById('chat-section').scrollIntoView({ behavior: 'smooth' })}
            className="btn-primary"
          >
            Start Chatting
          </button>
        </div>
      </section>

      {/* Featured Properties */}
      <div className="container" style={{ marginTop: '-50px', position: 'relative', zIndex: 20 }}>
        <div style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          marginBottom: '20px',
          padding: '0 10px'
        }}>
          <h2 style={{ fontSize: '2rem' }}>Featured Properties</h2>
        </div>

        {loading ? (
          <p>Loading properties...</p>
        ) : (
          <div style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))',
            gap: '30px',
            marginBottom: '80px'
          }}>
            {properties.map((p) => (
              <div key={p.id} style={{ height: '400px' }}>
                <PropertyCard property={p} />
              </div>
            ))}
          </div>
        )}
      </div>

      {/* AI Chat Section */}
      <section id="chat-section" className="container" style={{ marginBottom: '50px' }}>
        <div className="glass-panel" style={{ padding: '40px', borderRadius: '30px' }}>
          <div style={{ textAlign: 'center', marginBottom: '30px' }}>
            <h2 style={{ fontSize: '2.5rem', marginBottom: '10px' }}>AI Real Estate Assistant</h2>
            <p style={{ color: 'var(--text-secondary)' }}>
              Ask me anything! e.g., "Find me a 3 bedroom house in Lekki under 100M"
            </p>
          </div>

          <div style={{ height: '600px' }}>
            <ChatWindow />
          </div>
        </div>
      </section>

    </div>
  );
}
