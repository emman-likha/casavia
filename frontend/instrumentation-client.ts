// Sentry in the browser. Next.js loads this file before the app starts.
import * as Sentry from "@sentry/nextjs";

import { getSentryOptions } from "@/lib/sentryOptions/sentryOptions";

Sentry.init(
  getSentryOptions({
    dsn: process.env.NEXT_PUBLIC_SENTRY_DSN,
    nodeEnv: process.env.NODE_ENV,
  }),
);

// Records client-side page navigations as performance traces.
export const onRouterTransitionStart = Sentry.captureRouterTransitionStart;
