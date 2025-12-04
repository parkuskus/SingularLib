"use client";
import * as React from "react";
import { Button } from "@/components/ui/button";
import BookPopup from "@/components/BookPopup";
import Link from "next/link";

export interface BookCardProps {
  id: string;
  title: string;
  author?: string;
  year?: number | string;
  cover?: string; // url
}

export const BookCard: React.FC<BookCardProps> = ({
  id,
  title,
  author,
  year,
  cover,
}) => {
  return (
    <article className="flex flex-col bg-transparent h-[520px]">
      <div className="rounded-xl overflow-hidden shadow-lg bg-linear-to-b from-[#0e0520] to-[#1b1033] h-full flex flex-col">
        <div
          className="h-90 w-full bg-cover bg-center"
          style={{
            backgroundImage: `url(${cover ?? "/images/cover-placeholder.jpg"})`,
          }}
        />

        <div className="p-5 bg-[#24203C] flex-1 flex flex-col justify-between">
          <div>
            <h3 className="text-lg md:text-xl font-bold text-white mb-1 line-clamp-2">
              {title}
            </h3>
            {/* <p className="text-sm text-gray-300 mb-2">{author}</p> */}
            {/* <p className="text-xs text-gray-400 mb-4">{year}</p> */}
          </div>

          <div className="pt-2">
            <Link href={`/books/${id}`}>
              <Button
                size="lg"
                variant="default"
                className="w-full justify-center glow-btn glow-btn-soft"
              >
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth={1.5}
                  className="mr-2 h-4 w-4"
                  aria-hidden="true"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    d="M2.5 12s3.5-6.5 9.5-6.5S21.5 12 21.5 12s-3.5 6.5-9.5 6.5S2.5 12 2.5 12z"
                  />
                  <circle cx="12" cy="12" r="3" className="fill-current" />
                </svg>
                View Details
              </Button>
            </Link>
          </div>
        </div>
      </div>
    </article>
  );
};

export default BookCard;
