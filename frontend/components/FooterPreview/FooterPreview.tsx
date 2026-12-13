import { connection } from "next/server";

import Footer from "@/components/Footer/Footer";
import PreviewEditMode from "@/components/PreviewEditMode/PreviewEditMode";
import { getCopyrightYear } from "@/lib/getCopyrightYear/getCopyrightYear";
import { getNavigation } from "@/lib/getNavigation/getNavigation";
import { getNavigationPreview } from "@/lib/getNavigationPreview/getNavigationPreview";

type Props = { searchParams: Promise<Record<string, string | string[] | undefined>> };

export default async function FooterPreview({ searchParams }: Props) {
  await connection();
  const { token } = await searchParams;
  const footer = typeof token === "string" && token ? await getNavigationPreview("footer", token) : null;
  if (!footer) {
    return (
      <main className="mx-auto max-w-xl px-4 py-24 text-center">
        <h1 className="font-serif text-3xl">Footer preview unavailable</h1>
        <p className="mt-4">Open the preview from the Footer editor in Wagtail to get a fresh link.</p>
      </main>
    );
  }

  const [{ navbar }, year] = await Promise.all([getNavigation(), getCopyrightYear()]);
  return <><PreviewEditMode /><Footer settings={footer} navbar={navbar} year={year} preview /></>;
}
