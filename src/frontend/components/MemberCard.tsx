"use client";

import * as React from "react";

export interface MemberCardProps {
  name: string;
  role?: string;
  bio?: string;
  avatarSrc?: string;
  roleLink?: string;
}

const MemberCard: React.FC<MemberCardProps> = ({ name, role, bio, avatarSrc, roleLink }) => {
  return (
    <article className="group w-72 bg-[#16122B] rounded-xl p-6 shadow-lg transform-gpu hover:-translate-y-1 transition-shadow duration-200 relative">
      <div className="absolute -top-8 left-1/2 -translate-x-1/2">
        {avatarSrc ? (
          <img
            src={avatarSrc}
            alt={`${name} avatar`}
            className="w-24 h-24 rounded-full object-cover ring-4 ring-[#0d0713] bg-white"
          />
        ) : (
          <div className="w-24 h-24 rounded-full bg-white flex items-center justify-center ring-4 ring-[#0d0713]">
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.5} className="w-8 h-8 text-gray-400">
              <path strokeLinecap="round" strokeLinejoin="round" d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4z" />
              <path strokeLinecap="round" strokeLinejoin="round" d="M4 20a8 8 0 0116 0" />
            </svg>
          </div>
        )}
      </div>

      <div className="mt-12 text-center">
        <h3 className="text-lg font-bold text-white">{name}</h3>
        {role ? (
          roleLink ? (
            <a href={roleLink} className="text-sm text-[#7a6cff] font-semibold block mt-1">
              {role}
            </a>
          ) : (
            <div className="text-sm text-[#7a6cff] font-semibold mt-1">{role}</div>
          )
        ) : null}

        {bio ? (
          <p className="mt-4 text-sm text-gray-300 leading-relaxed">{bio}</p>
        ) : null}
      </div>

      <div
        aria-hidden
        className="pointer-events-none absolute inset-0 rounded-xl opacity-0 group-hover:opacity-100 transition-opacity duration-300"
        style={{ boxShadow: "0 28px 80px rgba(106,90,249,0.18)" }}
      />
    </article>
  );
};

export default MemberCard;
