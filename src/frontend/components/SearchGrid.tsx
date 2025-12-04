"use client";
import { useState, useEffect } from "react";
import BookCard from "@/components/BookCard";

interface Book {
  id: string;
  title: string;
  cover: string;
  similarity: number | null;
}

interface SearchGridProps {
  query?: string | "";
  file?: File | null;
  pageSize?: number;
  searchType?: "image" | "lsa"; // NEW: tipe pencarian untuk file
}

export default function SearchGrid({
  query,
  file,
  pageSize = 12,
  searchType,
}: SearchGridProps) {
  const [books, setBooks] = useState<Book[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [currentPage, setCurrentPage] = useState(1);

  const fileKey = file
    ? `${file.name}-${file.size}-${file.lastModified}`
    : null;

  useEffect(() => {
    const controller = new AbortController();
    async function fetchBooks() {
      console.log("=== SearchGrid fetchBooks ===");
      console.log("query:", query);
      console.log("file:", file);

      setLoading(true);
      setError(null);
      try {
        const url =
          query && query.trim()
            ? `http://localhost:8000/search/title?title=${encodeURIComponent(
                query.trim()
              )}`
            : file && searchType === "image"
            ? "http://localhost:8000/search/image?top_k=12"
            : file && searchType === "lsa"
            ? "http://localhost:8000/search/lsa"
            : "http://localhost:8000/books";

        console.log("Fetching URL:", url);

        const formData = new FormData();
        if (file instanceof File) {
          formData.append("file", file, file.name);
          console.log(
            "FormData file appended:",
            file.name,
            file.type,
            file.size
          );
        }

        const res = file
          ? await fetch(url, {
              signal: controller.signal,
              method: "POST",
              body: formData,
            })
          : await fetch(url, { signal: controller.signal });

        console.log("Response status:", res.status);

        if (!res.ok) throw new Error(`Failed to fetch (${res.status})`);
        const data = await res.json();

        const bookList = data.books || data.results || [];

        const normalized: Book[] = bookList.map((b: any) => ({
          id: b.id || b.book_id,
          title: b.title,
          cover: b.cover,
          similarity: file
            ? typeof b.similarity === "number"
              ? b.similarity
              : 0
            : null,
        }));

        console.log("Normalized books:", normalized);
        setBooks(normalized);
      } catch (err) {
        if ((err as any).name === "AbortError") return;
        console.error("Fetch error:", err);
        if ((err as any).name === "AbortError") return;
        setError(err instanceof Error ? err.message : "Unknown error");
        setBooks([]);
      } finally {
        setLoading(false);
      }
    }

    fetchBooks();
    return () => controller.abort();
  }, [query, fileKey, searchType]);

  useEffect(() => {
    setCurrentPage(1);
  }, [books.length, query]);

  const totalPages = Math.max(1, Math.ceil(books.length / pageSize));
  const startIndex = (currentPage - 1) * pageSize;
  const currentBooks = books.slice(startIndex, startIndex + pageSize);

  const getPageNumbers = (): (number | string)[] => {
    const pages: (number | string)[] = [];
    if (totalPages <= 7) {
      for (let i = 1; i <= totalPages; i++) pages.push(i);
      return pages;
    }

    pages.push(1);
    const left = Math.max(2, currentPage - 1);
    const right = Math.min(totalPages - 1, currentPage + 1);

    if (left > 2) pages.push("left-ellipsis");
    for (let i = left; i <= right; i++) pages.push(i);
    if (right < totalPages - 1) pages.push("right-ellipsis");

    pages.push(totalPages);
    return pages;
  };

  if (loading) {
    return (
      <section className="container mx-auto px-4 py-8 text-center">
        <p className="text-white text-xl">Loading books...</p>
      </section>
    );
  }

  if (error) {
    return (
      <section className="container mx-auto px-4 py-8 text-center">
        <p className="text-red-400 text-xl">Error: {error}</p>
      </section>
    );
  }

  return (
    <section className="container mx-auto px-4 py-8">
      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-6 gap-6">
        {currentBooks.map((b) => (
          <div key={b.id} className="relative">
            <BookCard id={b.id} title={b.title} cover={b.cover} />
            {file && (
              <div className="absolute top-3 right-3 bg-purple-600/90 backdrop-blur-sm px-3 py-1 rounded-full">
                <span className="text-white text-sm font-semibold">
                  {typeof b.similarity === "number"
                    ? `${(b.similarity * 100).toFixed(1)}% match`
                    : "—"}
                </span>
              </div>
            )}
          </div>
        ))}
      </div>

      {/* Pagination */}
      {totalPages > 1 && (
        <div className="flex items-center justify-center gap-2 mt-10">
          <button
            onClick={() => setCurrentPage((p) => Math.max(1, p - 1))}
            disabled={currentPage === 1}
            className="h-9 w-9 flex items-center justify-center rounded-md border border-white/20 text-sm text-white/80 hover:bg-white/10 disabled:opacity-40 disabled:cursor-not-allowed"
          >
            &#8249;
          </button>

          {getPageNumbers().map((item, idx) => {
            if (typeof item === "string") {
              return (
                <span
                  key={item + idx}
                  className="h-9 px-2 flex items-center justify-center text-sm text-white/60"
                >
                  ...
                </span>
              );
            }

            const page = item;
            const isActive = page === currentPage;
            return (
              <button
                key={page}
                onClick={() => setCurrentPage(page)}
                className={`h-9 min-w-9 px-3 flex items-center justify-center rounded-md border text-sm transition-colors ${
                  isActive
                    ? "bg-white text-black border-white"
                    : "border-white/20 text-white/80 hover:bg-white/10"
                }`}
              >
                {page}
              </button>
            );
          })}

          <button
            onClick={() => setCurrentPage((p) => Math.min(totalPages, p + 1))}
            disabled={currentPage === totalPages}
            className="h-9 w-9 flex items-center justify-center rounded-md border border-white/20 text-sm text-white/80 hover:bg-white/10 disabled:opacity-40 disabled:cursor-not-allowed"
          >
            &#8250;
          </button>
        </div>
      )}
    </section>
  );
}
