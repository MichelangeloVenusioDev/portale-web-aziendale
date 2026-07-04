import axios from "axios";

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000/api",
  headers: { "Content-Type": "application/json" },
});

export async function list(endpoint) {
  const { data } = await api.get(endpoint);
  return Array.isArray(data) ? data : data.results || data;
}

export async function create(endpoint, payload) {
  const { data } = await api.post(endpoint, payload);
  return data;
}

