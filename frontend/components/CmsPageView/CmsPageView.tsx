import { notFound } from "next/navigation";

import PageTemplate from "@/components/PageTemplate/PageTemplate";
import { getPage } from "@/lib/getPage/getPage";
import { pathFromSlug } from "@/lib/pathFromSlug/pathFromSlug";

type Props = { params: Promise<{ slug?: string[] }> };

/** Load the Wagtail page for the current URL and render it, or show the 404 page. */
export default async function CmsPageView({ params }: Props) {
  const { slug } = await params;
  const page = await getPage(pathFromSlug(slug));
  if (!page) notFound();
  return <PageTemplate page={page} />;
}
