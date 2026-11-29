import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { handleRevalidate } from "./handleRevalidate";

const { revalidateTag } = vi.hoisted(() => ({ revalidateTag: vi.fn() }));
vi.mock("next/cache", () => ({ revalidateTag }));

function request(body: unknown, secret?: string) {
  const headers: Record<string, string> = { "content-type": "application/json" };
  if (secret !== undefined) headers["x-revalidate-secret"] = secret;
  return new Request("http://frontend:3000/api/revalidate", {
    method: "POST",
    headers,
    body: typeof body === "string" ? body : JSON.stringify(body),
  });
}

describe("handleRevalidate", () => {
  beforeEach(() => {
    vi.stubEnv("REVALIDATE_SECRET", "s3cret");
  });

  afterEach(() => {
    vi.unstubAllEnvs();
    revalidateTag.mockClear();
  });

  it("refreshes the CMS cache when Wagtail sends the right secret", async () => {
    const res = await handleRevalidate(request({ tag: "cms" }, "s3cret"));
    expect(res.status).toBe(200);
    expect(await res.json()).toEqual({ revalidated: true, tag: "cms" });
    expect(revalidateTag).toHaveBeenCalledWith("cms", { expire: 0 });
  });

  it("defaults to the CMS tag when the body has none", async () => {
    await handleRevalidate(request({}, "s3cret"));
    expect(revalidateTag).toHaveBeenCalledWith("cms", { expire: 0 });
  });

  it("rejects a wrong or missing secret", async () => {
    expect((await handleRevalidate(request({ tag: "cms" }, "wrong"))).status).toBe(401);
    expect((await handleRevalidate(request({ tag: "cms" }))).status).toBe(401);
    expect(revalidateTag).not.toHaveBeenCalled();
  });

  it("rejects everything when no secret is configured", async () => {
    vi.stubEnv("REVALIDATE_SECRET", "");
    expect((await handleRevalidate(request({ tag: "cms" }, ""))).status).toBe(401);
  });

  it("only allows the CMS tag", async () => {
    const res = await handleRevalidate(request({ tag: "other" }, "s3cret"));
    expect(res.status).toBe(400);
    expect(revalidateTag).not.toHaveBeenCalled();
  });

  it("rejects a body that is not JSON", async () => {
    const res = await handleRevalidate(request("not json", "s3cret"));
    expect(res.status).toBe(400);
  });
});
