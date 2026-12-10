// lib/api.js
// Thin client for the Flask backend. The base URL can be overridden with the
// NEXT_PUBLIC_API_BASE env var (see .env.local.example).

const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:5000";

export async function sendMessage(message) {
  const res = await fetch(`${API_BASE}/api/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message }),
  });
  if (!res.ok) throw new Error(`Backend returned ${res.status}`);
  const data = await res.json();
  return data.response; // { matched, answer, question, category, confidence, suggestions, top_results }
}

export async function getQuickReplies() {
  const res = await fetch(`${API_BASE}/api/quick-replies`);
  if (!res.ok) throw new Error(`Backend returned ${res.status}`);
  const data = await res.json();
  return data.quick_replies;
}
