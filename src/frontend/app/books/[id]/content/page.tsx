"use client";
import { useParams, useRouter } from "next/navigation";
import { useState, useEffect } from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { ArrowLeft, X } from "lucide-react";
import Navbar from "@/components/Navbar";

interface Book {
  id: string;
  title: string;
  author: string;
  cover: string | null;
  year?: number;
}

export default function BookContent() {
  const { id } = useParams();
  const router = useRouter();
  
  const [book, setBook] = useState<Book | null>(null);
  const [content, setContent] = useState<string>("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    
    async function fetchBookData() {
      setLoading(true);
      setError(null);
      
      try {
        // Fetch book metadata
        const bookRes = await fetch(`http://localhost:8000/books/${id}`, {
          signal: controller.signal,
        });
        
        if (!bookRes.ok) throw new Error(`Failed to fetch book (${bookRes.status})`);
        const bookData = await bookRes.json();
        setBook(bookData);

        // Fetch book content (txt file)
        const contentRes = await fetch(`http://localhost:8000/books/${id}/content`, {
          signal: controller.signal,
        });
        
        if (!contentRes.ok) throw new Error(`Failed to fetch content (${contentRes.status})`);
        
        // Check if response is JSON or plain text
        const contentType = contentRes.headers.get("content-type");
        let textContent: string;
        
        if (contentType?.includes("application/json")) {
          const jsonData = await contentRes.json();
          textContent = jsonData.content || jsonData.text || "";
        } else {
          textContent = await contentRes.text();
        }
        
        // Replace literal \n with actual newlines and \r with nothing
        textContent = textContent
          .replace(/\\r\\n/g, "\n")
          .replace(/\\r/g, "")
          .replace(/\\n/g, "\n");
        
        setContent(textContent);
        
      } catch (err) {
        if ((err as any).name === "AbortError") return;
        console.error("Fetch error:", err);
        setError(err instanceof Error ? err.message : "Unknown error");
      } finally {
        setLoading(false);
      }
    }

    if (id) {
      fetchBookData();
    }

    return () => controller.abort();
  }, [id]);

  const handleGoBack = () => {
    router.back();
  };

  if (loading) {
    return (
      <main className="min-h-screen relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1] bg-fixed bg-center bg-cover">
        <Navbar />
        <div className="flex items-center justify-center h-[calc(100vh-4rem)]">
          <p className="text-white text-xl">Loading book...</p>
        </div>
      </main>
    );
  }

  if (error || !book) {
    return (
      <main className="min-h-screen relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1] bg-fixed bg-center bg-cover">
        <Navbar />
        <div className="flex items-center justify-center h-[calc(100vh-4rem)]">
          <div className="text-center">
            <p className="text-red-400 text-xl mb-4">
              {error || "Book not found"}
            </p>
            <Button onClick={handleGoBack}>Go Back</Button>
          </div>
        </div>
      </main>
    );
  }

  return (
    <main className="min-h-screen relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1] bg-fixed bg-center bg-cover">
      <Navbar />
      
      {/* Container for card + floating button */}
      <div className="relative max-w-5xl mx-auto my-8 px-4">
        {/* Floating Back Button - positioned relative to card container */}
        <Button
          variant="secondary"
          size="icon"
          className="fixed top-24 left-[max(1rem,calc((100vw-64rem)/2-3rem))] z-40 rounded-full shadow-lg bg-card hover:bg-[#2a2540] border border-white/20"
          onClick={handleGoBack}
        >
          <ArrowLeft className="w-4 h-4 text-white" />
        </Button>

        <Card className="glass-card">
          {/* Cropped Cover Banner */}
          {book.cover && (
            <div className="w-full h-24 md:h-32 overflow-hidden rounded-t-lg">
              <img
                src={book.cover}
                alt={`${book.title} banner`}
                className="w-full h-full object-cover object-center"
              />
            </div>
          )}

          <CardContent className="p-10 md:p-12">
            {/* Book Title and Info */}
            <div className="mb-8 border-b border-border pb-6">
              <h1 className="text-2xl md:text-3xl font-bold mb-2">{book.title}</h1>
              <p className="text-muted-foreground">
                {book.author}
                {book.year && ` • ${book.year}`}
              </p>
            </div>

            {/* Book Content - preserves original text formatting */}
            <div className="prose prose-invert max-w-none">
              <pre className="text-foreground/90 leading-relaxed whitespace-pre-wrap font-sans text-base bg-transparent p-0 m-0">
                {content || "No content available."}
              </pre>
            </div>

            {/* Close Book Button */}
            <div className="mt-12 flex justify-center">
              <Button
                variant="outline"
                size="lg"
                onClick={handleGoBack}
                className="gap-2"
              >
                <X className="w-4 h-4" />
                Close Book
              </Button>
            </div>
          </CardContent>
        </Card>
      </div>
    </main>
  );
}