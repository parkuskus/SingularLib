"use client";
import { useState } from "react";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { BookCard } from "@/components/BookCard";
import { Search as SearchIcon, Upload, X } from "lucide-react";
import { Card } from "@/components/ui/card";
import Navbar from "@/components/Navbar"

const mockResults = [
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

export default function Search() {
  const [searchQuery, setSearchQuery] = useState("");
  const [uploadedImage, setUploadedImage] = useState<string | null>(null);
  const [showResults, setShowResults] = useState(false);

  const handleImageUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      const reader = new FileReader();
      reader.onloadend = () => {
        setUploadedImage(reader.result as string);
        setShowResults(true);
      };
      reader.readAsDataURL(file);
    }
  };

  const handleTextSearch = () => {
    if (searchQuery.trim()) {
      setShowResults(true);
    }
  };

  return (
    <main className="min-h-screen relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1]">
      <Navbar/>

      <div className="container mx-auto px-4 relative">
        <div className="max-w-5xl mx-auto">
          <div className="text-center mb-12">
            <h1 className="text-4xl md:text-5xl font-bold mb-4 bg-gradient-hero bg-clip-text text-transparent">
              Search Our Library
            </h1>
            <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
              Find books using text keywords or upload a book cover image for similarity search
            </p>
          </div>

          <Tabs defaultValue="text" className="w-full">
            <TabsList className="w-full max-w-md mx-auto mb-8">
              <TabsTrigger value="text">Text Search</TabsTrigger>
              <TabsTrigger value="image">Image Search</TabsTrigger>
            </TabsList>

            <TabsContent value="text" className="space-y-8">
              <Card className="p-6 glass-card">
                <div className="flex gap-2">
                  <Input
                    placeholder="Search by title, author, or keywords..."
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    onKeyPress={(e) => e.key === "Enter" && handleTextSearch()}
                    className="text-base"
                  />
                  <Button onClick={handleTextSearch}>
                    <SearchIcon className="w-5 h-5" />
                  </Button>
                </div>
              </Card>

              {showResults && (
                <div className="space-y-6">
                  <div className="flex items-center justify-between">
                    <h2 className="text-2xl font-semibold">Search Results</h2>
                    <p className="text-muted-foreground">{mockResults.length} books found</p>
                  </div>
                  <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
                    {mockResults.map((book) => (
                      <BookCard key={book.id} {...book} />
                    ))}
                  </div>
                </div>
              )}
            </TabsContent>

            <TabsContent value="image" className="space-y-8">
              <Card className="p-8 glass-card">
                <div className="space-y-6">
                  <div className="text-center">
                    <h3 className="text-xl font-semibold mb-2">Upload Book Cover</h3>
                    <p className="text-muted-foreground">
                      Upload an image to find similar books based on cover similarity
                    </p>
                  </div>

                  {!uploadedImage ? (
                    <label className="flex flex-col items-center justify-center w-full h-64 border-2 border-dashed rounded-lg cursor-pointer hover:bg-muted/50 transition-colors border-border">
                      <div className="flex flex-col items-center justify-center pt-5 pb-6">
                        <Upload className="w-12 h-12 mb-4 text-muted-foreground" />
                        <p className="mb-2 text-sm text-muted-foreground">
                          <span className="font-semibold">Click to upload</span> or drag and drop
                        </p>
                        <p className="text-xs text-muted-foreground">PNG, JPG or WEBP (MAX. 10MB)</p>
                      </div>
                      <input
                        type="file"
                        className="hidden"
                        accept="image/*"
                        onChange={handleImageUpload}
                      />
                    </label>
                  ) : (
                    <div className="space-y-4">
                      <div className="relative max-w-xs mx-auto">
                        <img
                          src={uploadedImage}
                          alt="Uploaded cover"
                          className="w-full rounded-lg shadow-card"
                        />
                        <Button
                          variant="destructive"
                          size="icon"
                          className="absolute top-2 right-2"
                          onClick={() => {
                            setUploadedImage(null);
                            setShowResults(false);
                          }}
                        >
                          <X className="w-4 h-4" />
                        </Button>
                      </div>
                      <Button className="w-full" onClick={() => setShowResults(true)}>
                        Find Similar Books
                      </Button>
                    </div>
                  )}
                </div>
              </Card>

              {showResults && uploadedImage && (
                <div className="space-y-6">
                  <div className="flex items-center justify-between">
                    <h2 className="text-2xl font-semibold">Similar Books</h2>
                    <p className="text-muted-foreground">Sorted by similarity</p>
                  </div>
                  <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
                    {mockResults.map((book) => (
                      <BookCard key={book.id} {...book} />
                    ))}
                  </div>
                </div>
              )}
            </TabsContent>
          </Tabs>
        </div>
      </div>
    </main>
  );
}
