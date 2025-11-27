"use client";
import { useState } from "react";
import { BookThumbnail, useBooks } from './components/books'
import Image from "next/image";
import HeroPage from '@/components/HeroPage';


export default function Home() {
  return (
    <div className="min-h-screen">
      <HeroPage />
    </div>
  );
}
