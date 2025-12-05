"use client";
import { useState } from "react";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { Search as SearchIcon, Upload, X, FileText, Image as ImageIcon } from "lucide-react";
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
  const [fileSearched, setFileSearched] = useState(false);
  const [fileLoading, setFileLoading] = useState(false);
  const [uploadedFile, setUploadedFile] = useState<File | null>(null);
  const [uploadedImage, setUploadedImage] = useState<string | null>(null);
  const [uploadedTextContent, setUploadedTextContent] = useState<string | null>(null);
  const [fileType, setFileType] = useState<"image" | "text" | null>(null);
  const [isDragging, setIsDragging] = useState(false);

  const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      processFile(file);
    }
  };

  const processFile = async (file: File) => {
    // Reset states
    setUploadedImage(null);
    setUploadedTextContent(null);
    setFileType(null);
    
    if (file.type.startsWith("image/")) {
      // Process image file
      setFileType("image");
      setUploadedFile(file);
      const reader = new FileReader();
      reader.onloadend = () => {
        setUploadedImage(reader.result as string);
      };
      reader.readAsDataURL(file);
    } else if (file.type === "text/plain" || file.name.endsWith(".txt")) {
      // Process text file
      setFileType("text");
      setUploadedFile(file);
      const reader = new FileReader();
      reader.onloadend = () => {
        setUploadedTextContent(reader.result as string);
      };
      reader.readAsText(file);
    }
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

  const handleFileSearch = async () => {
    if (!uploadedFile) return;

    setFileLoading(true);
    setFileSearched(true);
    try {
      // TODO: Backend integration
      // if fileType === "image" -> call image similarity endpoint
      // if fileType === "text" -> call LSA search endpoint
    } catch (err) {
      console.error("File search failed:", err);
      setImageResults([]);
    } finally {
      setFileLoading(false);
    }
  };

  const clearUploadedFile = () => {
    setUploadedImage(null);
    setUploadedTextContent(null);
    setUploadedFile(null);
    setFileType(null);
    setFileSearched(false);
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
            Find books using text keywords or upload a file for
            similarity search
          </p>
        </div>

        <Tabs defaultValue="text" className="w-full">
          <TabsList className="w-full max-w-md mx-auto mb-8">
            <TabsTrigger value="text">Text Search</TabsTrigger>
            <TabsTrigger value="file">File Search</TabsTrigger>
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

          <TabsContent value="file" className="space-y-8">
            <div className="w-full px-10 sm:px-25">
              <Card className="p-8 glass-card">
                <div className="space-y-6">
                  <div className="text-center">
                    <h3 className="text-xl font-semibold mb-2">
                      Upload File
                    </h3>
                    <p className="text-muted-foreground">
                      Upload an image to find similar book covers, or a .txt file to search by content using LSA
                    </p>
                  </div>

                  {!uploadedFile ? (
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
                          Images (PNG, JPG, WEBP) or Text files (.txt)
                        </p>
                      </div>
                      <input
                        type="file"
                        className="hidden"
                        accept="image/*,.txt,text/plain"
                        onChange={handleFileUpload}
                      />
                    </label>
                  ) : (
                    <div className="space-y-4">
                      {/* Image Preview */}
                      {fileType === "image" && uploadedImage && (
                        <div className="relative max-w-xs mx-auto">
                          <img
                            src={uploadedImage}
                            alt="Uploaded cover"
                            className="w-full rounded-lg shadow-card"
                          />
                          <Button
                            size="icon"
                            className="absolute top-2 right-2"
                            onClick={clearUploadedFile}
                          >
                            <X className="w-4 h-4" />
                          </Button>
                          <div className="absolute bottom-2 left-2 bg-black/70 px-2 py-1 rounded flex items-center gap-1">
                            <ImageIcon className="w-3 h-3" />
                            <span className="text-xs">Image Search</span>
                          </div>
                        </div>
                      )}

                      {/* Text File Preview */}
                      {fileType === "text" && uploadedTextContent && (
                        <div className="flex gap-3 max-w-md mx-auto">
                          <div className="flex-1 bg-muted/30 border border-border rounded-lg p-4 max-h-64 overflow-y-auto">
                            <div className="flex items-center gap-2 mb-3 pb-2 border-b border-border">
                              <FileText className="w-5 h-5 text-primary" />
                              <span className="font-medium text-sm">{uploadedFile.name}</span>
                              <span className="text-xs text-muted-foreground ml-auto">
                                {(uploadedFile.size / 1024).toFixed(1)} KB
                              </span>
                            </div>
                            <p className="text-sm text-muted-foreground whitespace-pre-wrap line-clamp-10">
                              {uploadedTextContent}
                            </p>
                            {uploadedTextContent.length > 500 && (
                              <p className="text-xs text-muted-foreground mt-2 italic">
                                ... (preview truncated)
                              </p>
                            )}
                            <div className="mt-3 pt-2 border-t border-border">
                              <div className="bg-black/70 px-2 py-1 rounded inline-flex items-center gap-1">
                                <FileText className="w-3 h-3" />
                                <span className="text-xs">LSA Search</span>
                              </div>
                            </div>
                          </div>

                          <div className="flex items-center">
                            <Button
                              size="icon"
                              onClick={clearUploadedFile}
                            >
                              <X className="w-4 h-4" />
                            </Button>
                          </div>
                        </div>
                      )}

                      <Button
                        className="w-full"
                        onClick={handleFileSearch}
                        disabled={fileLoading}
                      >
                        {fileLoading 
                          ? "Searching..." 
                          : fileType === "image" 
                            ? "Find Similar Book Covers" 
                            : "Find Related Books (LSA)"
                        }
                      </Button>
                    </div>
                  )}
                </div>
              </Card>

              {/* SearchGrid */}
              {fileSearched && uploadedFile && !fileLoading && (
                <div className="space-y-6 mt-8">
                  <div className="flex items-center justify-between">
                    <h2 className="text-2xl font-semibold">
                      {fileType === "image" ? "Similar Books" : "Related Books"}
                    </h2>
                    <p className="text-muted-foreground">
                      {fileType === "image" ? "Sorted by visual similarity" : "Sorted by content relevance (LSA)"}
                    </p>
                  </div>
                  <SearchGrid 
                    file={uploadedFile} 
                    searchType={fileType === "image" ? "image" : "lsa"} 
                  />
                </div>
              )}
            </div>
          </TabsContent>
        </Tabs>
      </div>
    </main>
  );
}