import api from "./axios";

export const getProperties = () => api.get("/properties");
export const getProperty = (id) => api.get(`/properties/${id}`);

export const askPropertyAI = (id, question) =>
  api.post(`/ai/ask-property?property_id=${id}&question=${question}`);

export const chatWithAI = (question) =>
  api.post("/ai/chat", { question });
