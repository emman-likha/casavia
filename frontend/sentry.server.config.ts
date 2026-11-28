// Sentry in the Node.js server runtime. Loaded by instrumentation.ts.
import * as Sentry from "@sentry/nextjs";

import { getSentryOptions } from "@/lib/sentryOptions/sentryOptions";

Sentry.init(
  getSentryOptions({
    dsn: process.env.NEXT_PUBLIC_SENTRY_DSN,
    nodeEnv: process.env.NODE_ENV,
  }),
);
