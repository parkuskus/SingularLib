import { useState, useEffect } from 'react';
import { ImageF } from './imagefallback'

interface RawBook {
    title  : string;
    cover  : string;
    txt    : string;
}

type RawBookData = Record<string, RawBook>;

interface Book {
    id     : number;
    title  : string;
    cover  : string;
    txt    : string;
}

interface BookSelector {
    book: Book;
}

export function getBooks () {
    const [books, setBooks] = useState<Book[]>([]);

    useEffect(() => {
    async function load() {
        const res = await fetch("http://localhost:8000/books"); // gnti abis be
        const data = await res.json() as RawBookData;

        const arr = Object.entries(data).map(([id, info]) => ({
        id: Number(id),
        title: info.title,
        cover: info.cover,
        txt: info.txt
        }));

        setBooks(arr);
    }

    load();
    }, []);

    return books;
}

export function BookThumbnail ({book}: BookSelector) {
    return (
        <div className="group cursor-pointer">
            <div className="relative overflow-hidden rounded-xl bg-white border-2 border-blue-100 transition-all hover:border-blue-300 hover:shadow-lg">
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