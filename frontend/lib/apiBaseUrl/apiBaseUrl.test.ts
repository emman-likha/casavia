import { afterEach, describe, expect, it, vi } from "vitest";

import { apiBaseUrl } from "./apiBaseUrl";

describe("apiBaseUrl", () => {
  afterEach(() => {
    vi.unstubAllEnvs();
  });

  it("prefers the internal Docker URL for server-side fetches", () => {
    vi.stubEnv("API_INTERNAL_URL", "http://backend:8000");
    vi.stubEnv("NEXT_PUBLIC_API_URL", "http://localhost:8000");
    expect(apiBaseUrl()).toBe("http://backend:8000");
  });

  it("falls back to the public API URL", () => {
    vi.stubEnv("API_INTERNAL_URL", "");
    vi.stubEnv("NEXT_PUBLIC_API_URL", "https://api.example.com");
    expect(apiBaseUrl()).toBe("https://api.example.com");
  });

  it("defaults to the local backend", () => {
    vi.stubEnv("API_INTERNAL_URL", "");
    vi.stubEnv("NEXT_PUBLIC_API_URL", "");
    expect(apiBaseUrl()).toBe("http://localhost:8000");
  });

  it("drops a trailing slash", () => {
    vi.stubEnv("API_INTERNAL_URL", "http://backend:8000/");
    expect(apiBaseUrl()).toBe("http://backend:8000");
  });
});
