"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { BookOpen, Sun } from "lucide-react";

export default function Navbar() {
  const pathname = usePathname();

  const navLinks = [
    { href: "/", label: "Home" },
    { href: "/search", label: "Search" },
    { href: "/books", label: "Books" },
    { href: "/about-us", label: "About Us" },
  ];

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
        <span className="px-3 text-lg font-semibold text-white">EigenPustaka</span>
      </div>

      {/* Right — Menu */}
      <div className="flex items-center gap-8">
        {navLinks.map((link) => {
          const isActive = pathname === link.href;
          return (
            <Link
              key={link.href}
              href={link.href}
              className={`transition hover:text-indigo-300 ${
                isActive
                  ? "font-semibold text-white"
                  : "text-gray-300"
              }`}
            >
              {link.label}
            </Link>
          );
        })}

        {/* Theme Toggle Icon */}
        <Sun className="w-5 h-5 text-gray-300 hover:text-indigo-300 cursor-pointer transition" />
      </div>
    </nav>
  );
}