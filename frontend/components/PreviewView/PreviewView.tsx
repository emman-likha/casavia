import { connection } from "next/server";

import PageTemplate from "@/components/PageTemplate/PageTemplate";
import PreviewEditMode from "@/components/PreviewEditMode/PreviewEditMode";
import { getPreviewPage } from "@/lib/getPreviewPage/getPreviewPage";
import { listGuides } from "@/lib/listGuides/listGuides";

type SearchParams = Record<string, string | string[] | undefined>;
type Props = { searchParams: Promise<SearchParams> };

function single(value: string | string[] | undefined): string | null {
  return typeof value === "string" && value ? value : null;
}

function Message({ title, text }: { title: string; text: string }) {
  return (
    <section className="mx-auto max-w-xl px-4 py-24 text-center">
      <h1 className="font-serif text-3xl">{title}</h1>
      <p className="mt-4 text-stone-700">{text}</p>
    </section>
  );
}

/**
 * What Wagtail's preview panel shows: the editor's unsaved draft, rendered with the same
 * templates as the live site. Wagtail loads /cms-preview?content_type=...&token=... in an iframe.
 */
export default async function PreviewView({ searchParams }: Props) {
  // Drafts change on every edit, so never try to prerender this: always render per request.
  // Without it, Next.js prerenders the route and errors on the uncached fetch reading the clock.
  await connection();
  const query = await searchParams;
  const contentType = single(query.content_type);
  const token = single(query.token);
  if (!contentType || !token) {
    return <Message title="This preview link is incomplete" text="Open the preview from the page editor in Wagtail." />;
  }

  const page = await getPreviewPage(contentType, token);
  if (!page) {
    return (
      <Message
        title="This preview has expired"
        text="Make a change in the editor, or close and reopen the preview panel, to refresh it."
      />
    );
  }
  // A listing page draft shows its new title/intro/body over its live list of guides. A new,
  // unsaved listing has no path (and no guides) yet, so it shows without the grid.
  const listing = page.type === "guides" && page.path ? await listGuides(page.path) : null;
  return <><PreviewEditMode /><PageTemplate page={page} listing={listing} preview /></>;
}
