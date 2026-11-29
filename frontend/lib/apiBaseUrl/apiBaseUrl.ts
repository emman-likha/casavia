/**
 * Base URL of the Wagtail backend for server-side fetches.
 * Inside Docker the frontend reaches it by service name (API_INTERNAL_URL);
 * elsewhere it uses the public API URL.
 */
export function apiBaseUrl(): string {
  const url = process.env.API_INTERNAL_URL || process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
  return url.replace(/\/$/, "");
}
