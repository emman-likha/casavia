import { revalidateTag } from "next/cache";

import { CMS_CACHE_TAG } from "@/lib/cms/cacheTag";

/**
 * Called by Wagtail (backend/cms/tasks.py) after a page is published or unpublished.
 * Expires every cached CMS fetch, so the next request loads fresh content from Wagtail.
 */
export async function handleRevalidate(request: Request): Promise<Response> {
  const secret = process.env.REVALIDATE_SECRET;
  if (!secret || request.headers.get("x-revalidate-secret") !== secret) {
    return Response.json({ revalidated: false, error: "Invalid secret" }, { status: 401 });
  }

  let body: { tag?: unknown };
  try {
    body = await request.json();
  } catch {
    return Response.json({ revalidated: false, error: "Body must be JSON" }, { status: 400 });
  }

  const tag = body.tag ?? CMS_CACHE_TAG;
  if (tag !== CMS_CACHE_TAG) {
    return Response.json({ revalidated: false, error: "Unknown tag" }, { status: 400 });
  }

  // { expire: 0 }: the next visitor gets fresh content, never a stale copy. Editors expect a
  // publish to show right away, and an unpublished page must not be served even once more.
  revalidateTag(CMS_CACHE_TAG, { expire: 0 });
  return Response.json({ revalidated: true, tag: CMS_CACHE_TAG });
}
