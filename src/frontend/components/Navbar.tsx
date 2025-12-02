"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { BookOpen, Sun, Menu, X } from "lucide-react";
import { useState } from "react";

export default function Navbar() {
  const pathname = usePathname();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const navLinks = [
    { href: "/", label: "Home" },
    { href: "/search", label: "Search" },
    { href: "/books", label: "Books" },
    { href: "/about-us", label: "About Us" },
  ];

  return (
    <nav
      className="
        sticky top-0 z-50
        w-full h-16 px-8
        flex items-center justify-between
        bg-[linear-gradient(90deg,#1a1530cc,#0d0b1acc)]
        backdrop-blur-md
        text-white
        shadow-md
      "
    >
      {/* Left — Logo */}
      <div className="flex items-center gap-2">
        <BookOpen className="w-6 h-6 text-indigo-400" />
        <span className="px-3 text-lg font-semibold text-white">EigenPustaka</span>
      </div>

      {/* Desktop Menu */}
      <div className="hidden md:flex items-center gap-8">
        {navLinks.map((link) => {
          const isActive = pathname === link.href;
          return (
            <Link
              key={link.href}
              href={link.href}
              className={`transition hover:text-indigo-300 ${
                isActive ? "font-semibold text-white" : "text-gray-300"
              }`}
            >
              {link.label}
            </Link>
          );
        })}
        <Sun className="w-5 h-5 text-gray-300 hover:text-indigo-300 cursor-pointer transition" />
      </div>

      {/* Mobile Menu Button */}
      <button
        className="md:hidden text-white"
        onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
      >
        {mobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
      </button>

      {/* Mobile Menu Dropdown */}
      {mobileMenuOpen && (
        <div className="absolute top-16 left-0 w-full bg-[#1a1530ee] backdrop-blur-md md:hidden flex flex-col items-center gap-4 py-6 shadow-lg">
          {navLinks.map((link) => {
            const isActive = pathname === link.href;
            return (
              <Link
                key={link.href}
                href={link.href}
                onClick={() => setMobileMenuOpen(false)}
                className={`transition hover:text-indigo-300 ${
                  isActive ? "font-semibold text-white" : "text-gray-300"
                }`}
              >
                {link.label}
              </Link>
            );
          })}
          <Sun className="w-5 h-5 text-gray-300 hover:text-indigo-300 cursor-pointer transition" />
        </div>
      )}
    </nav>
  );
}