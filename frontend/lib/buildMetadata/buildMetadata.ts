import type { Metadata } from "next";

import type { CmsPage } from "@/lib/cms/types";

/** Map a Wagtail page's SEO fields (Promote tab) to Next.js metadata. */
export function buildMetadata(page: CmsPage): Metadata {
  const { seo } = page;
  return {
    title: seo.title,
    description: seo.description || undefined,
    alternates: { canonical: seo.canonical ?? page.path },
    robots: seo.noindex ? { index: false, follow: false } : undefined,
    openGraph: {
      title: seo.title,
      description: seo.description || undefined,
      images: seo.og_image ? [seo.og_image] : [],
    },
  };
}
