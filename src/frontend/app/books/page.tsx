import Navbar from "@/components/Navbar";
import SearchGrid from "@/components/SearchGrid";
import TeamSection from "@/components/TeamSection";
import { Search, Image, Sparkles } from "lucide-react";


const page = () => {
  return (
    <main className="relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1]">
      <Navbar/>
      <div className="relative max-w-4xl  mx-auto text-center space-y-8 py-20">
        <div className="absolute inset-0 -z-1 h-full w-full bg-linear-to-b from-[#3B007D] to-[#280068]"></div>
        <h1 className="text-5xl md:text-[60px] font-bold bg-gradient-hero bg-clip-text text-[#7552e6]">
          Books Collection
        </h1>
        <p className="text-xl z-1 md:text-2xl text-[#a5a1a1] max-w-200 mx-auto ">
          Look for any books in this vast collection.
        </p>
      </div>

      <div className="relative max-w-4xl mx-auto text-center space-y-4 py-8 z-10">
        <h1 className="text-4xl md:text-4xl font-bold bg-gradient-hero bg-clip-text text-white">
          Featured Books
        </h1>
        <p className="text-3xl md:text-lg text-muted-foreground mx-auto font-semibold">
          Explore our collection of carefully curated academic and technical books
        </p>
      </div>
      <SearchGrid/>
    </main>
  );
};

export default page;