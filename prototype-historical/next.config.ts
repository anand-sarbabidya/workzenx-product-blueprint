import type { NextConfig } from "next";

const exporting = process.env.NEXT_STATIC_EXPORT === "1";

const nextConfig: NextConfig = {
  ...(exporting
    ? { output: "export" as const, trailingSlash: true }
    : { cacheComponents: true, partialPrefetching: true }),
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
