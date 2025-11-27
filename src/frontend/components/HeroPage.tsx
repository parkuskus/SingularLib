"use client";
import Link from "next/link";
import NavBar  from "@/components/Navbar";
import * as React from "react";

export default function HeroPage() {
  return (
    <section className="relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#4c2fa8]">
    <NavBar/>
      <div className="relative max-w-4xl mx-auto text-center space-y-8 py-40">
        <div className="absolute inset-0 -z-1 h-full w-full bg-linear-to-b from-[#3B007D] to-[#280068]"></div>
        <h1 className="text-5xl md:text-[100px] font-bold bg-gradient-hero bg-clip-text text-[#603dd3]">
          EigenPustaka
        </h1>
        <p className="text-xl z-1 md:text-2xl text-muted-foreground max-w-2xl mx-auto">
          A Digital Library Powered by Linear Algebra
        </p>
        <p className="text-base md:text-lg text-muted-foreground max-w-xl mx-auto font-semibold">
          Discover books through intelligent text similarity and image-based search.
          Experience the future of digital libraries.
        </p>

        <div className="flex gap-4 justify-center">
          <Link
            className={`group flex items-center gap-2 px-8 py-3 rounded-2xl
                       bg-linear-to-r from-[#7a6cff] to-[#6a5af9]
                       text-white font-semibold
                       shadow-lg shadow-purple-500/20
                       hover:opacity-90 transition`}
            href="/get-started"
          >
            Get Started
            <span className="transform group-hover:translate-x-1 transition">→</span>
          </Link>

          <Link
            className={`px-8 py-3 rounded-2xl
                       bg-black backdrop-blur-sm
                       text-white/90 font-semibold
                       hover:bg-[#2a1660] hover:opacity-80`}
            href="/about"
          >
            Learn More
          </Link>
        </div>
      </div>
      <div className="relative max-w-4xl mx-auto text-center space-y-4 py-25">
        <h1 className="text-4xl md:text-4xl font-bold bg-gradient-hero bg-clip-text text-white">
          Featured Books
        </h1>
        <p className="text-3xl  md:text-lg text-muted-foreground mx-auto font-semibold">
          Explore our collection of carefully curated academic and technical books
        </p>

      </div>
    </section>
  );
}
