"use client";

import * as Sentry from "@sentry/nextjs";
import { useEffect } from "react";

export interface GlobalErrorProps {
  error: Error & { digest?: string };
  reset: () => void;
}

/**
 * Last-resort error page for crashes in the root layout. It replaces the whole
 * page, so it renders its own <html> and <body>, and reports the error to Sentry.
 */
export default function GlobalError({ error, reset }: GlobalErrorProps) {
  useEffect(() => {
    Sentry.captureException(error);
  }, [error]);

  return (
    <html lang="en">
      <body>
        <main role="alert" style={{ fontFamily: "system-ui, sans-serif", padding: "4rem 1rem", textAlign: "center" }}>
          <h1>Something went wrong</h1>
          <p>We&apos;ve been notified and are looking into it.</p>
          <button type="button" onClick={reset}>
            Try again
          </button>
        </main>
      </body>
    </html>
  );
}
