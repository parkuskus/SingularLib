import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  /* config options here */
  output: "standalone", // Required for Docker deployment
  images: {
    remotePatterns: [
      {
        protocol: "http",
        hostname: "localhost",
        port: "8000",
        pathname: "/covers/**",
      },
      {
        protocol: "http",
        hostname: "backend",
        port: "8000",
        pathname: "/covers/**",
      },
      {
        // Allow any hostname for flexible deployment
        protocol: "http",
        hostname: "**",
        pathname: "/covers/**",
      },
      {
        protocol: "https",
        hostname: "**",
        pathname: "/covers/**",
      },
    ],
  },
};

export default nextConfig;
