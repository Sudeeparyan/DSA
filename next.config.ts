import type { NextConfig } from "next";

// Served at the site root by default. `CODE_REALM_BASE_PATH=/code-realm` builds the same static site
// for hosting inside AI World (its Code Realm portal); nothing changes when the variable is unset.
const basePath = process.env.CODE_REALM_BASE_PATH || "";

const nextConfig: NextConfig = {
  output: "export",
  ...(basePath ? { basePath } : {}),
  env: { NEXT_PUBLIC_BASE_PATH: basePath },
  images: { unoptimized: true },
  trailingSlash: true,
};

export default nextConfig;
