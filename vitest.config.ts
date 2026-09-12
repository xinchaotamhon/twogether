import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  test: {
    environment: "jsdom",
    globals: true,
    exclude: ["e2e/**", "labs/web-systems/**/*.test.mjs", "node_modules/**", "dist/**"],
  },
});
