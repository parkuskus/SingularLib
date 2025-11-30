"use client";
import * as React from "react";
import { useState, useEffect } from "react";
import BookCard from "@/components/BookCard";

interface Book {
  id: string;
  title: string;
  cover: string;
}

export default function SearchGrid() {
  const [books, setBooks] = useState<Book[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [currentPage, setCurrentPage] = useState(1);

  const pageSize = 12;

  useEffect(() => {
    async function fetchBooks() {
      try {
        const res = await fetch("http://localhost:8000/books/");
        if (!res.ok) throw new Error("Failed to fetch books");
        const data = await res.json();
        setBooks(data.books || []);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Unknown error");
      } finally {
        setLoading(false);
      }
    }
    fetchBooks();
  }, []);

  //DELET AJA
  // Reset ke halaman pertama kalau jumlah buku berubah (misal: data baru)
  useEffect(() => {
    setCurrentPage(1);
  }, [books.length]);

  const totalPages = Math.ceil(books.length / pageSize) || 1;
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
          <BookCard key={b.id} id={b.id} title={b.title} cover={b.cover} />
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
