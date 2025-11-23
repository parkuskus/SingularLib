"use client";
import { useState } from "react";
import { BookThumbnail, useBooks } from './components/books'
import Image from "next/image";

export default function Home() {
  const [searchQuery, setSearchQuery] = useState('');
  const [currentPage, setCurrentPage] = useState(1);
  const [isImageUploadOpen, setIsImageUploadOpen] = useState(false);
  const books = useBooks();

  const booksPerPage = 12;
  const totalPages = Math.ceil((books?.length || 0) / booksPerPage);
  
  { /* ngetes, nnti apus krn builtin */ }
  // const filteredBooks = (books || []).filter(book => 
  //   book.title.toLowerCase().includes(searchQuery.toLowerCase())
  // );

 { /* ini buat display yg diizinin aj nnti */}
  // const displayedBooks = filteredBooks.slice(
  //   (currentPage - 1) * booksPerPage,
  //   currentPage * booksPerPage
  // );

  return (
    <div className="min-h-screen bg-[#faf9f7]">
      {/* header */}
      <div className="bg-[#0a142e] py-8">
        <div className="max-w-7xl mx-auto px-6 text-center">
          <div className="flex items-center justify-center gap-3 mb-1">
            <h1 className="text-white">Digital Library</h1>
          </div>
          <p className="text-blue-200">Explore our collection of 500+ books</p>
        </div>
      </div>

      {/* main */}
      <div className="max-w-7xl mx-auto px-6 py-12">
        { /* search bar */ }
        <div className="max-w-2xl mx-auto mb-12">
          <div className="relative flex items-center">
            <svg
              xmlns="http://www.w3.org/2000/svg"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              className="w-5 h-5 text-blue-950 absolute left-4"
              viewBox="0 0 24 24"
            >
              <circle cx="11" cy="11" r="8" />
              <line x1="21" y1="21" x2="16.65" y2="16.65" />
            </svg>

            <input 
              className="w-full pl-12 pr-14 py-3 bg-white border-2 border-blue-950 rounded-full focus:outline-none focus:border-blue-800 focus:ring-2 focus:ring-blue-850 text-gray-700 placeholder-gray-400" 
              placeholder="Search by title, author, category, or image..." 
            />

            <button className="absolute right-3 p-2 hover:bg-gray-100 rounded-lg transition-colors">
              <svg
                xmlns="http://www.w3.org/2000/svg"
                fill="none"
                stroke="currentColor"
                strokeWidth="2"
                className="w-5 h-5 text-blue-950"
                viewBox="0 0 24 24"
              >
                <rect x="3" y="3" width="18" height="18" rx="2" ry="2" />
                <line x1="9" y1="9" x2="15" y2="15" />
                <line x1="15" y1="9" x2="9" y2="15" />
              </svg>
            </button>
          </div>
        </div>
        
        { /* buku + halaman soon */ }
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
          {books.map((book) => (
            <BookThumbnail key={book.id} book={book} />
          ))}
        </div>
      
      </div>

      {/* image uploadings */}
    </div>
  );
}
