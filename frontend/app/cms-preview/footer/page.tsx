import type { Metadata } from "next";
import { Suspense } from "react";

import FooterPreview from "@/components/FooterPreview/FooterPreview";

export const metadata: Metadata = {
  title: "Footer preview",
  robots: { index: false, follow: false },
  referrer: "no-referrer",
};

export default function FooterPreviewPage({ searchParams }: PageProps<"/cms-preview/footer">) {
  return <Suspense fallback={null}><FooterPreview searchParams={searchParams} /></Suspense>;
}
