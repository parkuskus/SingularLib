"use client";

import * as React from "react";
import Link from "next/link";

export interface FeatureCardProps {
  title: string;
  description: string;
  icon?: React.ReactNode;
  href?: string;
}

const FeatureCard: React.FC<FeatureCardProps> = ({ title, description, icon, href }) => {
  const content = (
    <div className="group relative bg-[#16122B] rounded-xl p-4 overflow-hidden border border-transparent hover:border-white/10 transition-colors duration-200 transform">
      <div
        className="absolute inset-0 rounded-xl pointer-events-none opacity-0 group-hover:opacity-100 transition-opacity duration-300"
        style={{ boxShadow: "0 28px 60px rgba(106,90,249,0.22)" }}
      />

      <div className="flex items-start gap-4">
        <div className="flex-none w-12 h-10 rounded-xl flex items-center justify-center bg-linear-to-br from-[#7a6cff] to-[#6a5af9] text-white shadow-md">
          {icon ?? (
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.5} className="w-5 h-5">
              <path strokeLinecap="round" strokeLinejoin="round" d="M21 21l-4.35-4.35" />
              <path strokeLinecap="round" strokeLinejoin="round" d="M11 19a8 8 0 100-16 8 8 0 000 16z" />
            </svg>
          )}
        </div>

        <div className="flex-1">
          <h3 className="text-xl font-semibold text-white">{title}</h3>
          <p className="mt-2 text-sm text-gray-300">{description}</p>
        </div>
      </div>

      <div className="mt-4">
        <div className="text-sm font-semibold text-white/90">Learn more →</div>
      </div>
    </div>
  );

  if (href) {
    return (
      <Link href={href} className="block w-full">
        {content}
      </Link>
    );
  }

  return content;
};

export default FeatureCard;
