import Navbar from "@/components/Navbar";
import SearchGrid from "@/components/SearchGrid";
import Link from "next/link";
import { Button } from "@/components/ui/button";
import TeamSection from "@/components/TeamSection";
import { Search, Image, Sparkles } from "lucide-react";

const page = () => {
  return (
    <main className="min-h-screen relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1] bg-fixed bg-center bg-cover">
      <Navbar />
      <div className="relative max-w-4xl  mx-auto text-center space-y-8 py-20">
        <div className="absolute inset-0 -z-1 h-full w-full bg-linear-to-b from-[#3B007D] to-[#280068]"></div>
        <h1 className="text-3xl md:text-[60px] font-bold bg-gradient-gen-animated bg-clip-text text-transparent">
          Books Collection
        </h1>

        <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
          Look for any books in this vast collection.
        </p>

        <Link href="/search">
          <Button variant="wave" size="lg" className="group glow-btn">
            Start Searching
            <span className="transform group-hover:translate-x-1 transition">
              →
            </span>
          </Button>
        </Link>
      </div>

      <SearchGrid />
    </main>
  );
};

export default page;
