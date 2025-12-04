"use client";
import Link from "next/link";
import NavBar  from "@/components/Navbar";
import * as React from "react";
import FeaturedGrid from "@/components/FeaturedGrid";
// import { useRouter } from "next/navigation";
import { Button } from "./ui/button";

export default function HeroPage() {
  return (
    <>
      <section className="relative min-h-screen flex flex-col bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1] bg-fixed bg-center bg-cover">
        <NavBar />
        <div className="flex-1 flex items-center justify-center">
          <div className="max-w-4xl text-center space-y-8 py-12">
            
            <h1 className="text-[90px] md:text-[100px] font-bold bg-gradient-hero-animated bg-clip-text text-transparent">
              SingularLib
            </h1>
            <p className="text-xl z-1 md:text-2xl text-[#a5a1a1] max-w-2xl mx-auto ">
              A Digital Library Powered by Linear Algebra
            </p>
            <p className="text-base md:text-lg text-[#a5a1a1] max-w-xl mx-auto">
              Discover books through intelligent text similarity and image-based search.
              Experience the future of digital libraries.
            </p>

            <div className="flex gap-4 justify-center">
              <Button
                variant="wave"
                size="lg"
                className="group"
                onClick={() =>
                  document.getElementById("featured")?.scrollIntoView({ behavior: "smooth", block: "start" })
                }
              >
                Get Started
                <span className="ml-2 text-xl md:text-xl transform group-hover:translate-x-1 transition-transform">↓</span>
              </Button>

              <Link href="/about-us">
                <Button size="lg" variant="outline">
                  Learn More
                </Button>
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Featured section moved outside hero so it appears only after scroll */}
      <section id="featured" className="relative flex flex-col py-16 bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1] bg-fixed bg-center bg-cover">
        <div className="max-w-4xl mx-auto text-center space-y-4">
          <h1 className="text-4xl md:text-4xl font-bold bg-gradient-hero bg-clip-text text-white">
            Featured Books
          </h1>
          <p className="text-3xl md:text-lg text-muted-foreground mx-auto font-semibold">
            Explore our collection of carefully curated academic and technical books
          </p>
        </div>

        {/* Featured grid */}
        <div className="relative z-10">
          <FeaturedGrid />
          <div className="mt-8 flex justify-center">
            <Link href="/search">
              <Button size="xl" className="group glow-btn">
                Start Exploring !
              </Button>
            </Link>
          </div>
        </div>
      </section>
    </>
  );
}
