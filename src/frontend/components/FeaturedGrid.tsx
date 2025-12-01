"use client";
import * as React from "react";
import { useState, useEffect } from "react";
import BookCard from "@/components/BookCard";

interface Book {
  id: string;
  title: string;
  cover: string;
}

export default function FeaturedGrid() {
  const [books, setBooks] = useState<Book[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchBooks() {
      try {
        const res = await fetch("http://localhost:8000/books/");
        if (!res.ok) throw new Error("Failed to fetch");
        const data = await res.json();
        // Show only first 6 books as featured
        setBooks((data.books || []).slice(0, 6));
      } catch (err) {
        console.error("Failed to fetch featured books:", err);
      } finally {
        setLoading(false);
      }
    }
    fetchBooks();
  }, []);

  if (loading) {
    return (
      <section className="container mx-auto px-4 py-8 text-center">
        <p className="text-white text-xl">Loading featured books...</p>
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
