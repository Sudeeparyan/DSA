"use client";

import { useEffect } from "react";

export function ServiceWorkerRegister() {
  useEffect(() => {
    if (typeof window === "undefined") return;
    if (!("serviceWorker" in navigator)) return;
    // Only register in production builds / static hosting
    if (process.env.NODE_ENV === "development") return;
    // Inside AI World (built with a base path) the host page owns the origin's root, so no worker.
    if (process.env.NEXT_PUBLIC_BASE_PATH) return;
    navigator.serviceWorker.register("/sw.js").catch(() => {
      /* ignore offline registration failures */
    });
  }, []);
  return null;
}
