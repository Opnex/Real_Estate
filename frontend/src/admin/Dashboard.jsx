import { useEffect, useState } from "react";
import api from "../api/axios";

export default function Dashboard() {
  const [stats, setStats] = useState({});

  useEffect(() => {
    api.get("/admin/dashboard/stats").then(res => setStats(res.data));
  }, []);

  return (
    <div>
      <h2>Admin Dashboard</h2>
      <p>Total Properties: {stats.total_properties}</p>
      <p>Total Bookings: {stats.total_bookings}</p>
      <p>Pending: {stats.pending_bookings}</p>
    </div>
  );
}
