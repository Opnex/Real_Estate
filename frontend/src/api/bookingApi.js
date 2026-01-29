import api from "./axios";

export const requestInspection = (propertyId, payload) =>
  api.post(`/bookings/property/${propertyId}`, payload);

// Admin Functions
export const getAdminStats = () => api.get("/admin/dashboard/stats");
export const getAllBookings = () => api.get("/admin/bookings");
export const approveBooking = (id) => api.post(`/admin/bookings/${id}/approve`);
export const rejectBooking = (id) => api.post(`/admin/bookings/${id}/reject`);
export const rescheduleBooking = (id, newDate) =>
  api.post(`/admin/bookings/${id}/reschedule`, { inspection_date: newDate });
