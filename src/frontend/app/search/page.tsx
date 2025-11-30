"use client";
import { useState } from "react";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { BookCard } from "@/components/BookCard";
import { Search as SearchIcon, Upload, X } from "lucide-react";
import { Card } from "@/components/ui/card";
import Navbar from "@/components/Navbar";

interface SearchResult {
  id: string;
  title: string;
  cover: string | null;
}

interface ImageSearchResult {
  book_id: string;
  title: string;
  cover: string | null;
  similarity: number;
}

export default function Search() {
  const [searchQuery, setSearchQuery] = useState("");
  const [uploadedImage, setUploadedImage] = useState<string | null>(null);
  const [results, setResults] = useState<SearchResult[]>([]);
  const [loading, setLoading] = useState(false);
  const [searched, setSearched] = useState(false);
  const [imageResults, setImageResults] = useState<ImageSearchResult[]>([]);
  const [imageSearched, setImageSearched] = useState(false);
  const [imageLoading, setImageLoading] = useState(false);
  const [uploadedFile, setUploadedFile] = useState<File | null>(null);

  const handleImageUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      setUploadedFile(file);
      const reader = new FileReader();
      reader.onloadend = () => {
        setUploadedImage(reader.result as string);
      };
      reader.readAsDataURL(file);
    }
  };

  const handleImageSearch = async () => {
    if (!uploadedFile) return;

    setImageLoading(true);
    setImageSearched(true);
    try {
      const formData = new FormData();
      formData.append("file", uploadedFile);

      const res = await fetch("http://localhost:8000/search/image?top_k=8", {
        method: "POST",
        body: formData,
      });
      if (res.ok) {
        const data = await res.json();
        setImageResults(data.results || []);
      }
    } catch (err) {
      console.error("Image search failed:", err);
      setImageResults([]);
    } finally {
      setImageLoading(false);
    }
  };

  const handleTextSearch = async () => {
    if (!searchQuery.trim()) return;

    setLoading(true);
    setSearched(true);
    try {
      const res = await fetch(
        `http://localhost:8000/search/title?title=${encodeURIComponent(
          searchQuery.trim()
        )}`
      );
      if (res.ok) {
        const data = await res.json();
        setResults(data.books || []);
      }
    } catch (err) {
      console.error("Search failed:", err);
      setResults([]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1]">
      <Navbar />

      <div className="container mx-auto px-4 relative">
        <div className="max-w-5xl mx-auto">
          <div className="text-center mb-12">
            <h1 className="text-4xl md:text-5xl font-bold mb-4 bg-gradient-hero bg-clip-text text-transparent">
              Search Our Library
            </h1>
            <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
              Find books using text keywords or upload a book cover image for
              similarity search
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

              {loading && (
                <div className="text-center py-8">
                  <p className="text-white text-lg">Searching...</p>
                </div>
              )}

              {searched && !loading && (
                <div className="space-y-6">
                  <div className="flex items-center justify-between">
                    <h2 className="text-2xl font-semibold">Search Results</h2>
                    <p className="text-muted-foreground">
                      {results.length} books found
                    </p>
                  </div>
                  {results.length > 0 ? (
                    <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
                      {results.map((book) => (
                        <BookCard
                          key={book.id}
                          id={book.id}
                          title={book.title}
                          cover={book.cover || undefined}
                        />
                      ))}
                    </div>
                  ) : (
                    <p className="text-center text-muted-foreground py-8">
                      No books found matching your search.
                    </p>
                  )}
                </div>
              )}
            </TabsContent>

            <TabsContent value="image" className="space-y-8">
              <Card className="p-8 glass-card">
                <div className="space-y-6">
                  <div className="text-center">
                    <h3 className="text-xl font-semibold mb-2">
                      Upload Book Cover
                    </h3>
                    <p className="text-muted-foreground">
                      Upload an image to find similar books based on cover
                      similarity
                    </p>
                  </div>

                  {!uploadedImage ? (
                    <label className="flex flex-col items-center justify-center w-full h-64 border-2 border-dashed rounded-lg cursor-pointer hover:bg-muted/50 transition-colors border-border">
                      <div className="flex flex-col items-center justify-center pt-5 pb-6">
                        <Upload className="w-12 h-12 mb-4 text-muted-foreground" />
                        <p className="mb-2 text-sm text-muted-foreground">
                          <span className="font-semibold">Click to upload</span>{" "}
                          or drag and drop
                        </p>
                        <p className="text-xs text-muted-foreground">
                          PNG, JPG or WEBP (MAX. 10MB)
                        </p>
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
                          size="icon"
                          className="absolute top-2 right-2"
                          onClick={() => {
                            setUploadedImage(null);
                            setUploadedFile(null);
                            setImageSearched(false);
                            setImageResults([]);
                          }}
                        >
                          <X className="w-4 h-4" />
                        </Button>
                      </div>
                      <Button
                        className="w-full"
                        onClick={handleImageSearch}
                        disabled={imageLoading}
                      >
                        {imageLoading ? "Searching..." : "Find Similar Books"}
                      </Button>
                    </div>
                  )}
                </div>
              </Card>

              {imageSearched && uploadedImage && !imageLoading && (
                <div className="space-y-6">
                  <div className="flex items-center justify-between">
                    <h2 className="text-2xl font-semibold">Similar Books</h2>
                    <p className="text-muted-foreground">
                      Sorted by similarity
                    </p>
                  </div>
                  {imageResults.length > 0 ? (
                    <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
                      {imageResults.map((book) => (
                        <div key={book.book_id} className="relative">
                          <BookCard
                            id={book.book_id}
                            title={book.title}
                            cover={book.cover || undefined}
                          />
                          {/* Similarity Badge */}
                          <div className="absolute top-3 right-3 bg-purple-600/90 backdrop-blur-sm px-3 py-1 rounded-full">
                            <span className="text-white text-sm font-semibold">
                              {(book.similarity * 100).toFixed(1)}% match
                            </span>
                          </div>
                        </div>
                      ))}
                    </div>
                  ) : (
                    <p className="text-center text-muted-foreground py-8">
                      No similar books found.
                    </p>
                  )}
                </div>
              )}
            </TabsContent>
          </Tabs>
        </div>
      </div>
    </main>
  );
}
