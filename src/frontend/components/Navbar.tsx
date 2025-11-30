import Link from "next/link";
import { BookOpen, Sun } from "lucide-react";

export default function Navbar() {
  return (
    <nav
      className="
        w-full h-16 px-8
        flex items-center justify-between
        bg-[linear-gradient(90deg,#1a1530,#0d0b1a)]
        text-white
        shadow-md
      "
    >
      {/* Left — Logo */}
      <div className="flex items-center gap-2">
        <BookOpen className="w-6 h-6 text-indigo-400" />
        <span className="text-lg font-semibold text-indigo-300">EigenPustaka</span>
      </div>

      {/* Right — Menu */}
      <div className="flex items-center gap-8">
        <Link
          href="/"
          className="font-semibold text-white hover:text-indigo-300 transition"
        >
          Home
        </Link>

        <Link
          href="/search"
          className="text-gray-300 hover:text-indigo-300 transition"
        >
          Search
        </Link>

        <Link
          href="/books"
          className="text-gray-300 hover:text-indigo-300 transition"
        >
          Books
        </Link>

        <Link
          href="/about-us"
          className="text-gray-300 hover:text-indigo-300 transition"
        >
          About Us
        </Link>

        {/* Theme Toggle Icon */}
        <Sun className="w-5 h-5 text-gray-300 hover:text-indigo-300 cursor-pointer transition" />
      </div>
    </nav>
  );
}
