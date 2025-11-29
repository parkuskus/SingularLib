"use client";
"use router";
// import { useParams, useNavigate } from "react-router-dom";
import { useParams, useRouter} from "next/navigation";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
// import { Badge } from "@/components/ui/badge";
import { ArrowLeft, Sparkles } from "lucide-react";
import { BookCard } from "@/components/BookCard";
import Navbar from "@/components/Navbar"
// import bookCover1 from "@/assets/book-cover-1.jpg";
// import bookCover2 from "@/assets/book-cover-2.jpg";
// import bookCover4 from "@/assets/book-cover-4.jpg";

const mockBook = {
  id: "1",
  title: "Linear Algebra and Its Applications",
  author: "Gilbert Strang",
  cover: "https://images.unsplash.com/photo-1507842217343-583bb7270b66?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=3",
  year: 2016,
  category: "Mathematics",
  description: "This leading textbook for first courses in linear algebra comes from the hugely experienced MIT lecturer and author Gilbert Strang. The book's tried and tested approach is direct, offering practical explanations and examples, while showing the beauty and variety of the subject.",
};

const similarBooks = [
  {
    id: "2",
    title: "Introduction to Linear Algebra",
    author: "Gilbert Strang",
    cover: "https://images.unsplash.com/photo-1507842217343-583bb7270b66?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=3",
    year: 2019,
  },
  {
    id: "3",
    title: "Matrix Analysis",
    author: "Roger A. Horn",
    cover: "https://images.unsplash.com/photo-1507842217343-583bb7270b66?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=3",
    year: 2012,
  },
  {
    id: "4",
    title: "Numerical Linear Algebra",
    author: "Lloyd N. Trefethen",
    cover: "https://images.unsplash.com/photo-1507842217343-583bb7270b66?q=80&w=800&auto=format&fit=crop&ixlib=rb-4.0.3&s=3",
    year: 1997,
  },
];

const page = () => {
  return (
    <main className="relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1]">
        <Navbar/>

        <div className="max-w-6xl mx-auto py-20">
            {/* main card */}
            <Card className="glass-card mb-12">
                <CardContent className="p-6 md:p-8">
                    <div className="grid md:grid-cols-[300px_1fr] gap-8 md:items-center">
                    <div className="aspect-[2/3] overflow-hidden rounded-lg shadow-card">
                        <img 
                            src={mockBook.cover} 
                            alt={`${mockBook.title} cover`}
                            className="w-full h-full object-cover"
                        />
                    </div>

                    <div className="space-y-6">
                        <div>
                        {/* <Badge className="mb-3">{mockBook.category}</Badge> */}
                        <h1 className="text-3xl md:text-4xl font-bold mb-2">{mockBook.title}</h1>
                        {/* <p className="text-xl text-muted-foreground mb-1">{mockBook.author}</p>
                        <p className="text-sm text-muted-foreground">Published: {mockBook.year}</p> */}
                        </div>

                        <div>
                        <h2 className="text-xl font-semibold mb-3">Brief</h2>
                        <p className="text-muted-foreground leading-relaxed">
                            {mockBook.description}
                        </p>
                        </div>

                        <Button className="shadow-glow">
                        <Sparkles className="w-4 h-4 mr-2" />
                        View Book Content
                        </Button>
                    </div>
                    </div>
                </CardContent>
            </Card>

            {/* Similar Books */}
            <div className="space-y-6">
            <div className="flex items-center justify-between">
                <h2 className="text-2xl md:text-3xl font-bold">Similar Books</h2>
                <p className="text-muted-foreground">Based on content similarity</p>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
                {similarBooks.map((book) => (
                <BookCard key={book.id} {...book} />
                ))}
            </div>
            </div>
        </div>

    </main>
  );
};

export default page;