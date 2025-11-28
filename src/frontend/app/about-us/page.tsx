import Navbar from "@/components/Navbar";
import FeatureCard from "@/components/FeatureCard";
import TeamSection from "@/components/TeamSection";
import { Search, Image, Sparkles } from "lucide-react";


const page = () => {
  return (
    <main className="relative bg-linear-to-br from-[#4f44b2] via-[#000000] to-[#714ee1]">
      <Navbar/>
      <div className="relative max-w-4xl  mx-auto text-center space-y-8 py-20">
        <div className="absolute inset-0 -z-1 h-full w-full bg-linear-to-b from-[#3B007D] to-[#280068]"></div>
        <h1 className="text-5xl md:text-[60px] font-bold bg-gradient-hero bg-clip-text text-[#7552e6]">
          About EigenPustaka
        </h1>
        <p className="text-xl z-1 md:text-2xl text-[#a5a1a1] max-w-200 mx-auto ">
          EigenPustaka is a modern digital library platform that leverages the power of linear algebra to revolutionize how you discover and explore books. Our advanced algorithms analyze text similarity and visual patterns to help you find exactly what you're looking for.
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

          <div className="relative max-w-6xl mx-auto py-8 z-10">
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
              {/* example feature cards with hover glow */}
              <FeatureCard
                title="Text-Based Search"
                description="Search through our vast collection using keywords, titles, or authors with intelligent text similarity algorithms."
                icon={<Search className="w-5 h-5" />}
                href={'/search'}
              />
              <FeatureCard
                title="Image-Based Search"
                description="Find books by cover or diagram — upload an image and we search visually similar books."
                icon={<Image className="w-5 h-5" />}
                href={'/search'}
              />
              <FeatureCard
                title="Fast Retrieval"
                description="Optimized LSA-backed indexes return accurate results quickly even for large corpora."
                icon={<Sparkles className="w-5 h-5" />}
                href={'/books'}
              />
            </div>
          </div>

          <div className="relative max-w-4xl mx-auto text-center space-y-4 py-8 z-10">
            <h1 className="text-4xl md:text-4xl font-bold bg-gradient-hero bg-clip-text text-white">
              Meet Our Team
            </h1>
            <p className="text-3xl md:text-lg text-muted-foreground mx-auto font-semibold">
              The brilliant minds behind EigenPustaka
            </p>
          </div>

          <TeamSection />
    </main>
  );
};

export default page;