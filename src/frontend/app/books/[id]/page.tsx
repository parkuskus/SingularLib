"use client";
import { useParams } from "next/navigation";
import { useState, useEffect } from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Sparkles, X } from "lucide-react";
import { BookCard } from "@/components/BookCard";
import Navbar from "@/components/Navbar";
import Link from "next/link";

interface Book {
  id: string;
  title: string;
  cover: string;
  content?: string;
}

interface Recommendation {
  book_id: string;
  title: string;
  cover: string;
  similarity: number;
}

const BookPreviewPage = () => {
  const params = useParams();
  const bookId = params?.id as string;

  const [book, setBook] = useState<Book | null>(null);
  const [similarBooks, setSimilarBooks] = useState<Recommendation[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showContent, setShowContent] = useState(false);
  const [fullContent, setFullContent] = useState<string>("");
  const [loadingContent, setLoadingContent] = useState(false);

  useEffect(() => {
    if (!bookId) return;

    async function fetchData() {
      try {
        // Fetch book detail
        const bookRes = await fetch(`http://localhost:8000/books/${bookId}`);
        if (!bookRes.ok) {
          const txt = await bookRes.text().catch(() => "");
          throw new Error(
            `HTTP ${bookRes.status}: ${txt || bookRes.statusText}`
          );
        }
        const bookData = await bookRes.json();

        if (bookData.error) {
          setError(bookData.error);
          return;
        }
        setBook(bookData);

        // Fetch recommendations (non-fatal)
        const recRes = await fetch(
          `http://localhost:8000/books/${bookId}/recommendations?top_k=4`
        );
        if (recRes.ok) {
          const recData = await recRes.json();
          setSimilarBooks(recData.results || []);
        } else {
          const txt = await recRes.text().catch(() => "");
          console.warn(
            `Recommendations fetch failed: HTTP ${recRes.status}: ${txt}`
          );
        }
      } catch (err) {
        setError(err instanceof Error ? err.message : "Unknown error");
      } finally {
        setLoading(false);
      }
    }
    fetchData();
  }, [bookId]);

  const handleViewContent = async () => {
    setLoadingContent(true);
    try {
    } catch (err) {
      console.error("Failed to fetch content:", err);
      setError(err instanceof Error ? err.message : "Failed to fetch content");
    } finally {
      setLoadingContent(false);
    }
  };

  if (loading) {
    return (
      <main className="relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1] min-h-screen">
        <Navbar />
        <div className="flex items-center justify-center py-40">
          <p className="text-white text-xl">Loading book...</p>
        </div>
      </main>
    );
  }

  if (error || !book) {
    return (
      <main className="relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1] min-h-screen">
        <Navbar />
        <div className="flex items-center justify-center py-40">
          <p className="text-red-400 text-xl">
            Error: {error || "Book not found"}
          </p>
        </div>
      </main>
    );
  }

  return (
    <main className="relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1]">
      <Navbar />

      <div className="max-w-6xl mx-auto py-20 px-4">
        {/* Main Card */}
        <Card className="glass-card mb-12">
          <CardContent className="p-6 md:p-8">
            <div className="grid md:grid-cols-[300px_1fr] gap-8">
              <div className="aspect-[2/3] overflow-hidden rounded-lg shadow-card">
                <img
                  src={book.cover}
                  alt={`${book.title} cover`}
                  className="w-full h-full object-cover"
                />
              </div>

              {/* Content - vertically centered */}
              <div className="flex flex-col justify-center space-y-4">
                <div>
                  <h1 className="text-3xl md:text-4xl font-bold mb-2">
                    {book.title}
                  </h1>
                </div>

                <div>
                  <h2 className="text-xl font-semibold mb-2">Description</h2>
                  <p className="text-muted-foreground leading-relaxed line-clamp-4">
                    {book.content || "No content available."}
                  </p>
                </div>

                <Link href={`/books/${book.id}/content`}>
                  <Button
                    className="glow-btn "
                    onClick={handleViewContent}
                    disabled={loadingContent}
                  >
                    <Sparkles className="w-4 h-4 mr-2" />
                    {loadingContent ? "Loading..." : "View Book's Content"}
                  </Button>
                </Link>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Similar Books */}
        {similarBooks.length > 0 && (
          <div className="space-y-6">
            <div className="flex items-center justify-between">
              <h2 className="text-2xl md:text-3xl font-bold">Similar Books</h2>
              <p className="text-muted-foreground">
                Based on content similarity
              </p>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
              {similarBooks.map((rec) => (
                <div key={rec.book_id} className="relative">
                  <BookCard
                    key={rec.book_id}
                    id={rec.book_id}
                    title={rec.title}
                    cover={rec.cover}
                  />
                  <div className="absolute top-3 right-3 bg-purple-600/90 backdrop-blur-sm px-3 py-1 rounded-full">
                    <span className="text-white text-sm font-semibold">
                      {typeof rec.similarity === "number"
                        ? `${(rec.similarity * 100).toFixed(1)}% match`
                        : "—"}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>

      {/* Content Modal */}
      {showContent && (
        <div className="fixed inset-0 bg-black/80 z-50 flex items-center justify-center p-4">
          <div className="bg-[#1a1a2e] rounded-xl w-full max-w-4xl max-h-[90vh] flex flex-col">
            {/* Modal Header */}
            <div className="flex items-center justify-between p-6 border-b border-white/10">
              <h2 className="text-2xl font-bold text-white">{book.title}</h2>
              <button
                onClick={() => setShowContent(false)}
                className="text-gray-400 hover:text-white transition-colors"
              >
                <X className="w-6 h-6" />
              </button>
            </div>

            {/* Modal Content - Scrollable */}
            <div className="flex-1 overflow-y-auto p-6">
              <div className="prose prose-invert max-w-none">
                <p className="text-gray-300 leading-relaxed whitespace-pre-wrap">
                  {fullContent || "No content available."}
                </p>
              </div>
            </div>
          </div>
        </div>
      )}
    </main>
  );
};

export default BookPreviewPage;
