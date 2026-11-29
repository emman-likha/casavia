import type { Metadata } from "next";
import { Suspense } from "react";

import PreviewView from "@/components/PreviewView/PreviewView";

// Wagtail's preview panel loads this page in an iframe (backend WAGTAIL_HEADLESS_PREVIEW).
// A real route takes precedence over the [[...slug]] catch-all, so don't create a
// Wagtail page with the slug "cms-preview" under Home.

export const metadata: Metadata = {
  title: "Preview",
  robots: { index: false, follow: false },
};

export default function PreviewPage({ searchParams }: PageProps<"/cms-preview">) {
  return (
    <Suspense fallback={null}>
      <PreviewView searchParams={searchParams} />
    </Suspense>
  );
}
