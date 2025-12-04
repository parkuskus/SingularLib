"use client";

import Link from "next/link";
import Image from "next/image";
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
      <Link href="/" className="mx-2 flex items-center gap-2">
        <Image
          src="/logo1.png"
          alt="SingularLib"
          width={35}
          height={35}
          className="object-contain"
        />
        <span className="px-3 text-lg font-semibold text-white">
          SingularLib
        </span>
      </Link>

      {/* Desktop Menu */}
      <div className="hidden md:flex items-center gap-4">
        {navLinks.map((link) => {
          const isActive =
            link.href === "/"
              ? pathname === "/"
              : pathname.startsWith(link.href);
          return (
            <Link
              key={link.href}
              href={link.href}
              className={`px-4 py-2 rounded-2xl transition ${
                isActive
                  ? "bg-[#24203C] font-semibold text-white"
                  : "text-gray-300 hover:text-indigo-300 hover:bg-white/5"
              }`}
            >
              {link.label}
            </Link>
          );
        })}
      </div>

      {/* Mobile Menu Button */}
      <button
        className="md:hidden text-white"
        onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
      >
        {mobileMenuOpen ? (
          <X className="w-6 h-6" />
        ) : (
          <Menu className="w-6 h-6" />
        )}
      </button>

      {/* Mobile Menu Dropdown */}
      {mobileMenuOpen && (
        <div className="absolute top-16 left-0 w-full bg-[#1a1530ee] backdrop-blur-md md:hidden flex flex-col items-center gap-2 py-6 shadow-lg">
          {navLinks.map((link) => {
            const isActive =
              link.href === "/"
                ? pathname === "/"
                : pathname.startsWith(link.href);
            return (
              <Link
                key={link.href}
                href={link.href}
                onClick={() => setMobileMenuOpen(false)}
                className={`px-4 py-2 rounded-xl transition ${
                  isActive
                    ? "bg-[#24203C] font-semibold text-white"
                    : "text-gray-300 hover:text-indigo-300 hover:bg-white/5"
                }`}
              >
                {link.label}
              </Link>
            );
          })}
        </div>
      )}
    </nav>
  );
}
