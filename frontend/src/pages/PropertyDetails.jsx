import { useParams, Link } from "react-router-dom";
import { useEffect, useState } from "react";
import { getProperty } from "../api/propertyApi";
import BookingForm from "../components/BookingForm";
import PropertyChatWindow from "../components/AIChat/PropertyChatWindow";

export default function PropertyDetails() {
  const { id } = useParams();
  const [property, setProperty] = useState(null);
  const [activeTab, setActiveTab] = useState("booking");

  useEffect(() => {
    getProperty(id).then((res) => setProperty(res.data));
  }, [id]);

  if (!property) return <div style={{ padding: "50px", textAlign: "center" }}>Loading Property...</div>;

  return (
    <div className="container" style={{ padding: "40px 20px" }}>
      <Link to="/" style={{ display: "inline-block", marginBottom: "20px", color: "var(--text-secondary)" }}>
        &larr; Back to Listings
      </Link>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "40px" }}>
        {/* Left Column: Image & Details */}
        <div>
          <div className="glass-panel" style={{ overflow: "hidden", marginBottom: "30px" }}>
            <img
              src={property.cover_image}
              alt={property.title}
              style={{ width: "100%", height: "400px", objectFit: "cover" }}
            />
          </div>

          <h1 style={{ fontSize: "2.5rem", marginBottom: "10px" }}>{property.title}</h1>
          <div style={{ display: "flex", gap: "10px", marginBottom: "20px" }}>
            <span style={{ background: "var(--accent)", padding: "4px 12px", borderRadius: "20px", fontSize: "0.9rem" }}>
              {property.property_type}
            </span>
            <span style={{ background: "var(--bg-secondary)", padding: "4px 12px", borderRadius: "20px", fontSize: "0.9rem" }}>
              {property.transaction_type}
            </span>
            <span style={{ background: "var(--bg-secondary)", padding: "4px 12px", borderRadius: "20px", fontSize: "0.9rem" }}>
              {property.city}, {property.state}
            </span>
          </div>

          <h2 style={{ color: "var(--success)", fontSize: "2rem", marginBottom: "20px" }}>
            ₦{property.price.toLocaleString()}
          </h2>

          <div className="glass-panel" style={{ padding: "30px" }}>
            <h3 style={{ marginBottom: "15px" }}>Description</h3>
            <p style={{ color: "var(--text-secondary)", lineHeight: "1.8" }}>
              {property.description}
            </p>
          </div>
        </div>

        {/* Right Column: Interaction Tabs */}
        <div>
          <div className="glass-panel" style={{ height: "100%", padding: "30px", display: "flex", flexDirection: "column" }}>

            <div style={{ display: "flex", gap: "10px", marginBottom: "30px" }}>
              <button
                onClick={() => setActiveTab("booking")}
                style={{
                  flex: 1,
                  padding: "12px",
                  background: activeTab === "booking" ? "var(--accent)" : "transparent",
                  border: activeTab === "booking" ? "none" : "1px solid var(--glass-border)",
                  borderRadius: "8px",
                  color: "white"
                }}
              >
                Book Inspection
              </button>
              <button
                onClick={() => setActiveTab("chat")}
                style={{
                  flex: 1,
                  padding: "12px",
                  background: activeTab === "chat" ? "var(--accent)" : "transparent",
                  border: activeTab === "chat" ? "none" : "1px solid var(--glass-border)",
                  borderRadius: "8px",
                  color: "white"
                }}
              >
                Ask AI Assistant
              </button>
            </div>

            <div style={{ flex: 1 }}>
              {activeTab === "booking" ? (
                <div style={{ animation: "fadeIn 0.3s" }}>
                  <BookingForm propertyId={id} />
                </div>
              ) : (
                <div style={{ height: "600px", animation: "fadeIn 0.3s" }}>
                  <PropertyChatWindow propertyId={id} propertyTitle={property.title} />
                </div>
              )}
            </div>

          </div>
        </div>
      </div>
      <style>{`
        @media (max-width: 768px) {
          div[style*="grid-template-columns"] { grid-template-columns: 1fr !important; }
        }
        @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
      `}</style>
    </div>
  );
}
