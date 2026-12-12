import { afterEach, expect, it, vi } from "vitest";

import { getCopyrightYear } from "./getCopyrightYear";

afterEach(() => vi.useRealTimers());

it("uses the current UTC year at the year boundary", async () => {
  vi.useFakeTimers();
  vi.setSystemTime(new Date("2026-12-31T23:59:59Z"));
  expect(await getCopyrightYear()).toBe(2026);

  vi.setSystemTime(new Date("2027-01-01T00:00:00Z"));
  expect(await getCopyrightYear()).toBe(2027);
});
