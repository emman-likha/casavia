export interface SentryEnv {
  /** The project's DSN. Sentry stays off when it is missing or blank. */
  dsn?: string;
  /** `process.env.NODE_ENV`: "production" in built images, "development" in `next dev`. */
  nodeEnv?: string;
}

export interface SentryOptions {
  dsn: string | undefined;
  enabled: boolean;
  environment: "production" | "development";
  tracesSampleRate: number;
  sendDefaultPii: false;
}

/**
 * Shared Sentry options for the browser, Node.js and edge runtimes.
 *
 * Callers must pass `process.env.NEXT_PUBLIC_SENTRY_DSN` and `process.env.NODE_ENV`
 * literally, because Next.js only inlines env values into the browser bundle when
 * they are written out in full.
 */
export function getSentryOptions({ dsn, nodeEnv }: SentryEnv): SentryOptions {
  const cleanDsn = dsn?.trim() ?? "";
  const isProduction = nodeEnv === "production";

  return {
    dsn: cleanDsn || undefined,
    enabled: cleanDsn !== "",
    environment: isProduction ? "production" : "development",
    // Sample 10% of requests for performance data in production to stay within the free quota.
    tracesSampleRate: isProduction ? 0.1 : 1.0,
    // Never send IP addresses, cookies or request bodies (visitors' chat questions).
    sendDefaultPii: false,
  };
}
