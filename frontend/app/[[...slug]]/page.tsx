import type { Metadata } from "next";
import { Suspense } from "react";

import CmsPageView from "@/components/CmsPageView/CmsPageView";
import { buildMetadata } from "@/lib/buildMetadata/buildMetadata";
import { getPage } from "@/lib/getPage/getPage";
import { pathFromSlug } from "@/lib/pathFromSlug/pathFromSlug";

// Every public URL ("/", "/renting-in-singapore", "/guides/lisbon") is a Wagtail page.
// Content is fetched at request time (the build has no backend) and cached until Wagtail
// publishes a change (see lib/getPage and app/api/revalidate).

export async function generateMetadata({ params }: PageProps<"/[[...slug]]">): Promise<Metadata> {
  const page = await getPage(pathFromSlug((await params).slug));
  return page ? buildMetadata(page) : {};
}

export default function Page({ params, searchParams }: PageProps<"/[[...slug]]">) {
  return (
    <Suspense fallback={null}>
      <CmsPageView params={params} searchParams={searchParams} />
    </Suspense>
  );
}
