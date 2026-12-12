import { notFound } from "next/navigation";

import PageTemplate from "@/components/PageTemplate/PageTemplate";
import type { GuidesListing } from "@/lib/cms/types";
import { getPage } from "@/lib/getPage/getPage";
import { listGuides } from "@/lib/listGuides/listGuides";
import { pathFromSlug } from "@/lib/pathFromSlug/pathFromSlug";

type SearchParams = Record<string, string | string[] | undefined>;
type Props = { params: Promise<{ slug?: string[] }>; searchParams?: Promise<SearchParams> };

function first(value: string | string[] | undefined) {
  return Array.isArray(value) ? value[0] : value;
}

/** Load the Wagtail page for the current URL and render it, or show the 404 page.
 *  An article listing (Guides, Tips, ...) also loads its guides for its ?category= and ?page= query. */
export default async function CmsPageView({ params, searchParams }: Props) {
  const { slug } = await params;
  const page = await getPage(pathFromSlug(slug));
  if (!page) notFound();

  let listing: GuidesListing | null = null;
  if (page.type === "guides") {
    const query = (await searchParams) ?? {};
    const pageNumber = Number(first(query.page) ?? "1");
    if (!Number.isInteger(pageNumber) || pageNumber < 1) notFound();
    listing = await listGuides(page.path, first(query.category) ?? "", pageNumber);
    if (!listing) notFound();
  }
  return <PageTemplate page={page} listing={listing} />;
}
