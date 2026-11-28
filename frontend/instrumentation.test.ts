// Next.js requires instrumentation.ts at the project root, so its test sits next to it
// instead of in its own folder.
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

const loaded = vi.hoisted(() => ({ server: 0, edge: 0 }));
const { captureRequestError } = vi.hoisted(() => ({ captureRequestError: vi.fn() }));

vi.mock("@sentry/nextjs", () => ({ captureRequestError }));
vi.mock("./sentry.server.config", () => {
  loaded.server += 1;
  return {};
});
vi.mock("./sentry.edge.config", () => {
  loaded.edge += 1;
  return {};
});

describe("instrumentation", () => {
  const originalRuntime = process.env.NEXT_RUNTIME;

  beforeEach(() => {
    vi.resetModules();
    loaded.server = 0;
    loaded.edge = 0;
  });

  afterEach(() => {
    if (originalRuntime === undefined) delete process.env.NEXT_RUNTIME;
    else process.env.NEXT_RUNTIME = originalRuntime;
  });

  it("loads the server config in the Node.js runtime", async () => {
    process.env.NEXT_RUNTIME = "nodejs";
    const { register } = await import("./instrumentation");

    await register();

    expect(loaded).toEqual({ server: 1, edge: 0 });
  });

  it("loads the edge config in the edge runtime", async () => {
    process.env.NEXT_RUNTIME = "edge";
    const { register } = await import("./instrumentation");

    await register();

    expect(loaded).toEqual({ server: 0, edge: 1 });
  });

  it("loads nothing when the runtime is unknown", async () => {
    delete process.env.NEXT_RUNTIME;
    const { register } = await import("./instrumentation");

    await register();

    expect(loaded).toEqual({ server: 0, edge: 0 });
  });

  it("reports server request errors to Sentry", async () => {
    const { onRequestError } = await import("./instrumentation");

    expect(onRequestError).toBe(captureRequestError);
  });
});
