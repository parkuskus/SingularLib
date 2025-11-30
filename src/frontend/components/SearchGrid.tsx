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
        {books.map((b) => (
          <BookCard key={b.id} id={b.id} title={b.title} cover={b.cover} />
        ))}
      </div>
    </section>
  );
}
