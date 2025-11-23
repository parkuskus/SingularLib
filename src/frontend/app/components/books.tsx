import { useState, useEffect } from 'react';
import { ImageF } from './imagefallback'

interface Book {
    id     : string;
    title  : string;
    cover  : string;
}

interface RawBook {
    total  : number;
    books  : Book[];
}

export function useBooks () {
    const [books, setBooks] = useState<Book[]>([]);

    useEffect(() => {
        async function load() {
            try {
                const res = await fetch("http://localhost:8000/books");    
                const data = await res.json() as RawBook;
            
                if (data && Array.isArray(data.books)) {
                    setBooks(data.books);
                } else {
                    console.error('Invalid data structure:', data);
                    setBooks([]);
                }
            } catch (error) {
                console.error('Failed to fetch books:', error);
                setBooks([]);
            }
        }

        load();
    }, []);

    return books;
}

export function BookThumbnail ({book} : {book : Book}) {
    return (
        <div className="group cursor-pointer">
            <div className="relative overflow-hidden rounded-xl bg-white border-2 border-blue-950 transition-all hover:border-blue-800 hover:shadow-lg">
                <div className="aspect-[3/4] overflow-hidden">
                <ImageF
                    src={book.cover}
                    alt={book.title}
                    className="w-full h-full object-cover transition-transform duration-300 group-hover:scale-105"
                />
                </div>
            </div>
            <div className="mt-4 px-1">
                <h3 className="text-gray-900 mb-1">{book.title}</h3>
            </div>
        </div>
    );
}