// "use client";
// import { useState, useRef, useEffect } from "react";
// import { BookThumbnail, useBooks } from "./components/books";
// import Image from "next/image";
// import HeroPage from "@/components/HeroPage";

// interface SearchResult {
//   book_id: string;
//   similarity: number;
//   distance: number;
//   title: string;
//   cover: string;
// }

// export default function Home() {
//   const [searchQuery, setSearchQuery] = useState("");
//   const [currentPage, setCurrentPage] = useState(1);
//   const [isImageUploadOpen, setIsImageUploadOpen] = useState(false);
//   const [selectedFile, setSelectedFile] = useState<File | null>(null);
//   const [previewUrl, setPreviewUrl] = useState<string | null>(null);
//   const [searchResults, setSearchResults] = useState<SearchResult[] | null>(
//     null
//   );
//   const [isSearching, setIsSearching] = useState(false);
//   const fileInputRef = useRef<HTMLInputElement>(null);
//   const books = useBooks();

//   const booksPerPage = 12;
//   const totalPages = Math.ceil((books?.length || 0) / booksPerPage);
//   {
//     /* ngetes, nnti apus krn builtin */
//   }
//   // const filteredBooks = (books || []).filter(book =>
//   //   book.title.toLowerCase().includes(searchQuery.toLowerCase())
//   // );
//   // Cleanup preview URL when component unmounts or preview changes
//   useEffect(() => {
//     return () => {
//       if (previewUrl) {
//         URL.revokeObjectURL(previewUrl);
//       }
//     };
//   }, [previewUrl]);

//   {
//     /* ini buat display yg diizinin aj nnti */
//   }
//   // const displayedBooks = filteredBooks.slice(
//   //   (currentPage - 1) * booksPerPage,
//   //   currentPage * booksPerPage
//   // );  // Handle image search

//   const handleImageSearch = async (file: File) => {
//     setIsSearching(true);
//     setSearchResults(null);

//     try {
//       const formData = new FormData();
//       formData.append("file", file);

//       const response = await fetch(
//         "http://localhost:8000/search/image?top_k=12",
//         {
//           method: "POST",
//           body: formData,
//         }
//       );

//       if (!response.ok) {
//         throw new Error("Search failed");
//       }

//       const data = await response.json();
//       setSearchResults(data.results || []);
//     } catch (error) {
//       console.error("Error searching image:", error);
//       alert("Failed to search image. Please make sure the backend is running.");
//     } finally {
//       setIsSearching(false);
//     }
//   };

//   // Display books based on search results or all books
//   const displayedBooks = searchResults
//     ? searchResults.map((result) => ({
//         id: result.book_id,
//         title: result.title,
//         cover: result.cover,
//       }))
//     : books;

//   return (
//     <div className="min-h-screen bg-[#faf9f7]">
//       {/* header */}
//       <div className="bg-[#0a142e] py-8">
//         <div className="max-w-7xl mx-auto px-6 text-center">
//           <div className="flex items-center justify-center gap-3 mb-1">
//             <h1 className="text-white">Digital Library</h1>
//           </div>
//           <p className="text-blue-200">Explore our collection of 500+ books</p>
//         </div>
//       </div>

//       {/* main */}
//       <div className="max-w-7xl mx-auto px-6 py-12">
//         {/* search bar */}
//         <div className="max-w-2xl mx-auto mb-12">
//           <div className="relative flex items-center">
//             <svg
//               xmlns="http://www.w3.org/2000/svg"
//               fill="none"
//               stroke="currentColor"
//               strokeWidth="2"
//               className="w-5 h-5 text-blue-950 absolute left-4"
//               viewBox="0 0 24 24"
//             >
//               <circle cx="11" cy="11" r="8" />
//               <line x1="21" y1="21" x2="16.65" y2="16.65" />
//             </svg>

//             <input
//               className="w-full pl-12 pr-14 py-3 bg-white border-2 border-blue-950 rounded-full focus:outline-none focus:border-blue-800 focus:ring-2 focus:ring-blue-850 text-gray-700 placeholder-gray-400"
//               placeholder="Search by title, author, category, or image..."
//               value={searchQuery}
//               onChange={(e) => setSearchQuery(e.target.value)}
//             />

//             {/* Image Upload Button */}
//             <button
//               onClick={() => {
//                 setIsImageUploadOpen(true);
//                 fileInputRef.current?.click();
//               }}
//               className="absolute right-12 p-2 hover:bg-gray-100 rounded-lg transition-colors"
//               title="Search by image"
//             >
//               <svg
//                 xmlns="http://www.w3.org/2000/svg"
//                 fill="none"
//                 stroke="currentColor"
//                 strokeWidth="2"
//                 className="w-5 h-5 text-blue-950"
//                 viewBox="0 0 24 24"
//               >
//                 <rect x="3" y="3" width="18" height="18" rx="2" ry="2" />
//                 <circle cx="8.5" cy="8.5" r="1.5" />
//                 <path d="M21 15l-5-5L5 21" />
//               </svg>
//             </button>

//             {/* Clear Button */}
//             {(searchQuery || searchResults) && (
//               <button
//                 onClick={() => {
//                   setSearchQuery("");
//                   setSearchResults(null);
//                   setSelectedFile(null);
//                   setPreviewUrl(null);
//                 }}
//                 className="absolute right-3 p-2 hover:bg-gray-100 rounded-lg transition-colors"
//                 title="Clear search"
//               >
//                 <svg
//                   xmlns="http://www.w3.org/2000/svg"
//                   fill="none"
//                   stroke="currentColor"
//                   strokeWidth="2"
//                   className="w-5 h-5 text-blue-950"
//                   viewBox="0 0 24 24"
//                 >
//                   <rect x="3" y="3" width="18" height="18" rx="2" ry="2" />
//                   <line x1="9" y1="9" x2="15" y2="15" />
//                   <line x1="15" y1="9" x2="9" y2="15" />
//                 </svg>
//               </button>
//             )}

//             {/* Hidden file input */}
//             <input
//               ref={fileInputRef}
//               type="file"
//               accept="image/*"
//               className="hidden"
//               onChange={(e) => {
//                 const file = e.target.files?.[0];
//                 if (file) {
//                   setSelectedFile(file);
//                   const url = URL.createObjectURL(file);
//                   setPreviewUrl(url);
//                   handleImageSearch(file);
//                 }
//               }}
//             />
//           </div>
//         </div>

//         {/* Search Results or All Books */}
//         {isSearching && (
//           <div className="text-center py-12">
//             <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-blue-950"></div>
//             <p className="mt-4 text-gray-600">Searching similar images...</p>
//           </div>
//         )}

//         {!isSearching && (
//           <>
//             {searchResults && searchResults.length > 0 && (
//               <div className="mb-6">
//                 <h2 className="text-2xl font-bold text-gray-900 mb-2">
//                   Search Results ({searchResults.length} books found)
//                 </h2>
//                 <p className="text-gray-600">
//                   Showing books similar to your uploaded image
//                 </p>
//               </div>
//             )}

//             {searchResults && searchResults.length === 0 && (
//               <div className="text-center py-12">
//                 <p className="text-gray-600">No similar books found.</p>
//               </div>
//             )}

//             <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
//               {(displayedBooks || [])
//                 .filter(
//                   (book) =>
//                     !searchQuery ||
//                     book.title.toLowerCase().includes(searchQuery.toLowerCase())
//                 )
//                 .map((book) => (
//                   <BookThumbnail key={book.id} book={book} />
//                 ))}
//             </div>
//           </>
//         )}
//       </div>

//       {/* Image Upload Modal */}
//       {isImageUploadOpen && (
//         <div
//           className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50"
//           onClick={() => setIsImageUploadOpen(false)}
//         >
//           <div
//             className="bg-white rounded-lg p-6 max-w-md w-full mx-4"
//             onClick={(e) => e.stopPropagation()}
//           >
//             <h2 className="text-2xl font-bold text-gray-900 mb-4">
//               Search by Image
//             </h2>

//             {previewUrl && (
//               <div className="mb-4">
//                 <img
//                   src={previewUrl}
//                   alt="Preview"
//                   className="w-full h-64 object-contain rounded-lg border-2 border-gray-200"
//                 />
//               </div>
//             )}

//             <div className="flex gap-3">
//               <button
//                 onClick={() => {
//                   fileInputRef.current?.click();
//                 }}
//                 className="flex-1 px-4 py-2 bg-blue-950 text-white rounded-lg hover:bg-blue-800 transition-colors"
//               >
//                 {selectedFile ? "Change Image" : "Select Image"}
//               </button>

//               {selectedFile && (
//                 <button
//                   onClick={() => {
//                     if (selectedFile) {
//                       handleImageSearch(selectedFile);
//                       setIsImageUploadOpen(false);
//                     }
//                   }}
//                   className="flex-1 px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors"
//                   disabled={isSearching}
//                 >
//                   {isSearching ? "Searching..." : "Search"}
//                 </button>
//               )}

//               <button
//                 onClick={() => {
//                   setIsImageUploadOpen(false);
//                   setSelectedFile(null);
//                   setPreviewUrl(null);
//                   if (fileInputRef.current) {
//                     fileInputRef.current.value = "";
//                   }
//                 }}
//                 className="px-4 py-2 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 transition-colors"
//               >
//                 Cancel
//               </button>
//             </div>
//           </div>
//         </div>
//       )}
//     </div>
//   );
// }

"use client";
import { useState } from "react";
import { BookThumbnail, useBooks } from './components/books'
import Image from "next/image";
import HeroPage from '@/components/HeroPage';

export default function Home() {
  return (
    <div className="min-h-screen">
      <HeroPage />
    </div>
  );
}