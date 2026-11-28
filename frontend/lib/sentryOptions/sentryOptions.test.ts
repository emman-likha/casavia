import { describe, expect, it } from "vitest";

import { getSentryOptions } from "./sentryOptions";

const DSN = "https://public@o0.ingest.sentry.io/0";

describe("getSentryOptions", () => {
  it("enables Sentry with production settings when a DSN is set in production", () => {
    expect(getSentryOptions({ dsn: DSN, nodeEnv: "production" })).toEqual({
      dsn: DSN,
      enabled: true,
      environment: "production",
      tracesSampleRate: 0.1,
      sendDefaultPii: false,
    });
  });

  it("samples every request in development", () => {
    const options = getSentryOptions({ dsn: DSN, nodeEnv: "development" });

    expect(options.environment).toBe("development");
    expect(options.tracesSampleRate).toBe(1.0);
  });

  it.each([undefined, "", "   "])("disables Sentry when the DSN is %j", (dsn) => {
    const options = getSentryOptions({ dsn, nodeEnv: "production" });

    expect(options.enabled).toBe(false);
    expect(options.dsn).toBeUndefined();
  });

  it("trims whitespace around the DSN", () => {
    expect(getSentryOptions({ dsn: `  ${DSN}\n`, nodeEnv: "production" }).dsn).toBe(DSN);
  });

  it("treats a missing or unknown NODE_ENV as development", () => {
    expect(getSentryOptions({ dsn: DSN }).environment).toBe("development");
    expect(getSentryOptions({ dsn: DSN, nodeEnv: "test" }).environment).toBe("development");
  });

  it("never sends personal data", () => {
    expect(getSentryOptions({ dsn: DSN, nodeEnv: "production" }).sendDefaultPii).toBe(false);
    expect(getSentryOptions({}).sendDefaultPii).toBe(false);
  });
});
