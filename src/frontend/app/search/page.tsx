"use client";
import { useState } from "react";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { BookCard } from "@/components/BookCard";
import { Search as SearchIcon, Upload, X } from "lucide-react";
import { Card } from "@/components/ui/card";
import Navbar from "@/components/Navbar";
import SearchGrid from "@/components/SearchGrid";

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
  const [results, setResults] = useState<SearchResult[]>([]);
  const [loading, setLoading] = useState(false);
  const [searched, setSearched] = useState(false);
  const [imageResults, setImageResults] = useState<ImageSearchResult[]>([]);
  const [imageSearched, setImageSearched] = useState(false);
  const [imageLoading, setImageLoading] = useState(false);
  const [uploadedFile, setUploadedFile] = useState<File | null>(null);
  const [uploadedImage, setUploadedImage] = useState<string | null>(null);
  const [isDragging, setIsDragging] = useState(false);

  const handleImageUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      processFile(file);
    }
  };

  const processFile = (file: File) => {
    if (!file.type.startsWith("image/")) return;
    setUploadedFile(file);
    const reader = new FileReader();
    reader.onloadend = () => {
      setUploadedImage(reader.result as string);
    };
    reader.readAsDataURL(file);
  };

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setIsDragging(true);
  };

  const handleDragLeave = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setIsDragging(false);
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setIsDragging(false);
    
    const file = e.dataTransfer.files?.[0];
    if (file) {
      processFile(file);
    }
  };

  const handleImageSearch = async () => {
    if (!uploadedFile) return;

    setImageLoading(true);
    setImageSearched(true);
    try {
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
    } catch (err) {
      console.error("Search failed:", err);
      setResults([]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1] bg-fixed bg-center bg-cover">
      <Navbar />

      <div className="relative max-w-screen-2xl mx-auto text-center space-y-8 py-15">
        <div className="text-center mb-12 mx-10">
          <h1 className="text-[50px] md:text-[60px] font-bold bg-gradient-gen-animated bg-clip-text text-transparent">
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
            <div className="w-full px-10 sm:px-25">
              <Card className="p-6 glass-card rounded-xl">
                <div className="flex gap-2">
                  <Input
                    placeholder="Search by title, author, or keywords..."
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    onKeyPress={(e) => e.key === "Enter" && handleTextSearch()}
                    className="text-base border-1 border-color-[#24203C] rounded-sm
                    focus:outline-none focus:border-transparent
                    focus-visible:ring-none focus-visible:ring-[#7C49FF]/70
                    focus-visible:ring-offset-2 focus-visible:ring-offset-[#0B091B]"
                  />
                  <Button onClick={handleTextSearch} variant="wave" className="group">
                    <SearchIcon className="w-5 h-5" />
                  </Button>
                </div>
              </Card>
            </div>

            {loading && (
              <div className="text-center py-8">
                <p className="text-white text-lg">Searching...</p>
              </div>
            )}

            {searched && !loading && <SearchGrid query={searchQuery} />}
          </TabsContent>

          <TabsContent value="image" className="space-y-8">
            <div className="w-full px-10 sm:px-25">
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
                    <label 
                      className={`flex flex-col items-center justify-center w-full h-64 border-2 border-dashed rounded-lg cursor-pointer transition-colors border-border ${
                        isDragging 
                          ? "bg-primary/20 border-primary" 
                          : "hover:bg-muted/50"
                      }`}
                      onDragOver={handleDragOver}
                      onDragLeave={handleDragLeave}
                      onDrop={handleDrop}
                    >
                      <div className="flex flex-col items-center justify-center pt-5 pb-6">
                        <Upload className={`w-12 h-12 mb-4 ${isDragging ? "text-primary" : "text-muted-foreground"}`} />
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

              {/* Show SearchGrid when imageSearched is true and we have a file */}
              {imageSearched && uploadedFile && !imageLoading && (
                <div className="space-y-6">
                  <div className="flex items-center justify-between">
                    <h2 className="text-2xl font-semibold">Similar Books</h2>
                    <p className="text-muted-foreground">
                      Sorted by similarity
                    </p>
                  </div>
                  <SearchGrid file={uploadedFile} />
                </div>
              )}
            </div>
          </TabsContent>
        </Tabs>
      </div>
    </main>
  );
}