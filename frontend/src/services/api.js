// Using a relative URL so requests go through the Vite proxy (avoids CORS in dev).
// In production, set VITE_API_BASE_URL to the deployed backend URL.
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '';

export const queryCivicGuide = async (query, topK = 5) => {
  const response = await fetch(`${API_BASE_URL}/api/v1/query`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ query, top_k: topK }),
  });

  if (!response.ok) {
    if (response.status === 422) {
      throw new Error('Invalid query — please make sure your question is not empty.');
    }
    throw new Error(`API error: HTTP ${response.status}`);
  }

  return response.json();
};
