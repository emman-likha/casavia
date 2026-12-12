import type { Metadata } from "next";
import { Suspense } from "react";

import NavbarPreview from "@/components/NavbarPreview/NavbarPreview";

export const metadata: Metadata = {
  title: "Navbar preview",
  robots: { index: false, follow: false },
  referrer: "no-referrer",
};

export default function NavbarPreviewPage({ searchParams }: PageProps<"/cms-preview/navbar">) {
  return <Suspense fallback={null}><NavbarPreview searchParams={searchParams} /></Suspense>;
}
