"use client";

import * as React from "react";
import MemberCard from "@/components/MemberCard";

export default function TeamSection() {
  const members = [
    {
      name: "Aurellio F",
      role: "Frontend Engineer",
      roleLink: "/about",
      avatarSrc: "/images/members/aurellio.jpg",
      bio: "Frontend developer focused on clean UI, performance, and delightful UX.",
    },
    {
      name: "Siti R.",
      role: "Data Scientist",
      avatarSrc: "/images/members/siti.jpg",
      bio: "Works on search pipelines and text processing for the backend.",
    },
    {
      name: "Budi H.",
      role: "ML Engineer",
      avatarSrc: "/images/members/budi.jpg",
      bio: "Optimizes models and retrieval for fast, accurate recommendations.",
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
            roleLink={m.roleLink}
            avatarSrc={m.avatarSrc}
            bio={m.bio}
          />
        ))}
      </div>
    </section>
  );
}
