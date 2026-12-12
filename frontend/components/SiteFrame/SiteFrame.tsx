import type { ReactNode } from "react";

import Footer from "@/components/Footer/Footer";
import Navbar from "@/components/Navbar/Navbar";
import { getCopyrightYear } from "@/lib/getCopyrightYear/getCopyrightYear";
import { getNavigation } from "@/lib/getNavigation/getNavigation";

export default async function SiteFrame({ children }: { children: ReactNode }) {
  const [{ navbar, footer }, year] = await Promise.all([getNavigation(), getCopyrightYear()]);

  return (
    <>
      <Navbar settings={navbar} />
      <main className="flex-1">{children}</main>
      <Footer settings={footer} navbar={navbar} year={year} />
    </>
  );
}
