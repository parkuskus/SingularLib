"use client";
import * as React from "react";
import BookCard from "@/components/BookCard";

const sampleBooks = [
  { id: "1", title: "Linear Algebra and Its Applications", author: "Gilbert Strang", year: 2016, cover: "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=1" },
  { id: "2", title: "Introduction to Algorithms", author: "Thomas H. Cormen", year: 2009, cover: "https://images.unsplash.com/photo-1519681393784-d120267933ba?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=2" },
  { id: "3", title: "Deep Learning", author: "Ian Goodfellow", year: 2016, cover: "https://images.unsplash.com/photo-1507842217343-583bb7270b66?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=3" },
  { id: "4", title: "Pattern Recognition", author: "Christopher M. Bishop", year: 2006, cover: "https://images.unsplash.com/photo-1526318472351-c75fcf0705b5?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=4" },
  { id: "5", title: "Artificial Intelligence", author: "Stuart Russell", year: 2020, cover: "https://images.unsplash.com/photo-1545235617-9465d1e61a45?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=5" },
  { id: "6", title: "Machine Learning Yearning", author: "Andrew Ng", year: 2018, cover: "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=6" },
  { id: "7", title: "Machine Learning Yearning", author: "Andrew Ng", year: 2018, cover: "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=6" },
  { id: "8", title: "Machine Learning Yearning", author: "Andrew Ng", year: 2018, cover: "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=6" },
  { id: "9", title: "Machine Learning Yearning", author: "Andrew Ng", year: 2018, cover: "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=6" },
  { id: "10", title: "Machine Learning Yearning", author: "Andrew Ng", year: 2018, cover: "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=6" },
  { id: "11", title: "Machine Learning Yearning", author: "Andrew Ng", year: 2018, cover: "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=6" },
];

export default function SearchGrid() {
  return (
    <section className="container mx-auto px-4 py-8">
      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-6 gap-6">
        {sampleBooks.map((b) => (
          <BookCard key={b.id} {...b} />
        ))}
      </div>
    </section>
  );
}
