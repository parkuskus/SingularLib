"use client";

import * as React from "react";
import MemberCard from "@/components/MemberCard";

export default function TeamSection() {
  const members = [
    {
      name: "Muhammad Aufar Rizqi Kusuma",
      role: "Fullstack Developer",
      roleLink: "/about",
      avatarSrc: "/aufar.jpg",
      bio: "Builds modern, responsive, and user-friendly web interfaces. Works with React/Next.js and ensures fast, clean, and well-integrated UI connected to backend APIs.",
    },
    {
      name: "Stavanus Agustaf Wongso",
      role: "Backend Developer",
      avatarSrc: "/nus.jpeg",
      bio: "Develops APIs, manages databases, and ensures the system is secure, fast, and scalable. Focuses on server architecture, integrations, and overall application performance.",
    },
    {
      name: "Vincent Rionarlie",
      role: "Frontend Developer",
      avatarSrc: "/vincent.jpeg",
      bio: "Works across both frontend and backend. Delivers end-to-end features by combining strong UI/UX implementation with robust server-side development.",
    },
  ];

  return (
    <section className="max-w-6xl mx-auto py-8">
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 justify-items-center">
        {members.map((m) => (
          <MemberCard
            key={m.name}
            name={m.name}
            role={m.role}
            avatarSrc={m.avatarSrc}
            bio={m.bio}
          />
        ))}
      </div>
    </section>
  );
}
