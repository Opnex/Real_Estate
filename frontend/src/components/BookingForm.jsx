import { useState } from "react";
import { requestInspection } from "../api/bookingApi";

export default function BookingForm({ propertyId }) {
  const [form, setForm] = useState({
    full_name: "",
    email: "",
    phone: "",
    inspection_date: "",
  });
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState(false);

  const submit = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      await requestInspection(propertyId, form);
      setSuccess(true);
      setForm({ full_name: "", email: "", phone: "", inspection_date: "" });
    } catch (err) {
      alert("Failed to book inspection. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const inputStyle = {
    width: "100%",
    padding: "14px 20px",
    background: "rgba(15, 23, 42, 0.6)",
    border: "1px solid var(--glass-border)",
    borderRadius: "12px",
    color: "var(--text-primary)",
    fontSize: "1rem",
    marginBottom: "16px",
    outline: "none",
    transition: "border-color 0.3s"
  };

  if (success) {
    return (
      <div style={{ textAlign: "center", padding: "40px", color: "var(--success)" }}>
        <h3 style={{ fontSize: "2rem", marginBottom: "16px" }}>✅ Request Sent!</h3>
        <p style={{ color: "var(--text-secondary)", marginBottom: "24px" }}>
          An agent will contact you shortly to confirm your inspection.
        </p>
        <button
          onClick={() => setSuccess(false)}
          className="btn-primary"
        >
          Book Another
        </button>
      </div>
    );
  }

  return (
    <form onSubmit={submit}>
      <h3 style={{ marginBottom: "20px", fontSize: "1.5rem" }}>Book Inspection</h3>

      <input
        required
        placeholder="Full Name"
        value={form.full_name}
        onChange={e => setForm({ ...form, full_name: e.target.value })}
        style={inputStyle}
      />

      <input
        required
        type="email"
        placeholder="Email Address"
        value={form.email}
        onChange={e => setForm({ ...form, email: e.target.value })}
        style={inputStyle}
      />

      <input
        required
        type="tel"
        placeholder="Phone Number"
        value={form.phone}
        onChange={e => setForm({ ...form, phone: e.target.value })}
        style={inputStyle}
      />

      <div style={{ marginBottom: "24px" }}>
        <label style={{ display: "block", marginBottom: "8px", color: "var(--text-secondary)" }}>
          Preferred Date & Time
        </label>
        <input
          required
          type="datetime-local"
          value={form.inspection_date}
          onChange={e => setForm({ ...form, inspection_date: e.target.value })}
          style={{ ...inputStyle, marginBottom: 0 }}
        />
      </div>

      <button
        type="submit"
        className="btn-primary"
        style={{ width: "100%" }}
        disabled={loading}
      >
        {loading ? "Sending..." : "Request Inspection"}
      </button>
    </form>
  );
}
