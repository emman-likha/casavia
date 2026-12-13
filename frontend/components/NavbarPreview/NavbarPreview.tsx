import { connection } from "next/server";

import Navbar from "@/components/Navbar/Navbar";
import PreviewEditMode from "@/components/PreviewEditMode/PreviewEditMode";
import { getNavigationPreview } from "@/lib/getNavigationPreview/getNavigationPreview";

type Props = { searchParams: Promise<Record<string, string | string[] | undefined>> };

export default async function NavbarPreview({ searchParams }: Props) {
  await connection();
  const { token } = await searchParams;
  const navbar = typeof token === "string" && token ? await getNavigationPreview("navbar", token) : null;
  if (!navbar) {
    return (
      <main className="mx-auto max-w-xl px-4 py-24 text-center">
        <h1 className="font-serif text-3xl">Navbar preview unavailable</h1>
        <p className="mt-4">Open the preview from the Navbar editor in Wagtail to get a fresh link.</p>
      </main>
    );
  }

  return <><PreviewEditMode /><Navbar settings={navbar} preview /></>;
}
