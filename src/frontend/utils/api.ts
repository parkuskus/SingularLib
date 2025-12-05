// API Configuration for the Digital Library Frontend
// Uses environment variable NEXT_PUBLIC_API_URL or defaults to localhost:8000

export const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

// API Endpoints (mixed trailing slashes based on backend behavior)
export const API_ENDPOINTS = {
  // Books
  books: `${API_BASE_URL}/books/`,
  book: (id: string) => `${API_BASE_URL}/books/${id}`,
  bookContent: (id: string) => `${API_BASE_URL}/books/${id}/content`,
  bookRecommendations: (id: string, topK: number = 6) =>
    `${API_BASE_URL}/books/${id}/recommendations?top_k=${topK}`,

  // Search
  searchTitle: (title: string) =>
    `${API_BASE_URL}/search/title?title=${encodeURIComponent(title)}`,
  searchImage: (topK: number = 12) =>
    `${API_BASE_URL}/search/image?top_k=${topK}`,
  searchLsa: `${API_BASE_URL}/search/lsa`,

  // Covers (static files)
  cover: (filename: string) => `${API_BASE_URL}/covers/${filename}`,
};

export default API_ENDPOINTS;
