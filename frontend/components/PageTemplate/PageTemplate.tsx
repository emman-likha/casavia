import ArticleTemplate from "@/components/ArticleTemplate/ArticleTemplate";
import GuidesTemplate from "@/components/GuidesTemplate/GuidesTemplate";
import HomeTemplate from "@/components/HomeTemplate/HomeTemplate";
import type { CmsPage, GuidesListing } from "@/lib/cms/types";

type Props = { page: CmsPage; listing?: GuidesListing | null; preview?: boolean };

/** Pick the layout for a Wagtail page type. New page types fall back to the article layout. */
export default function PageTemplate({ page, listing, preview }: Props) {
  if (page.type === "home") return <HomeTemplate page={page} preview={preview} />;
  if (page.type === "guides" && listing) return <GuidesTemplate page={page} listing={listing} preview={preview} />;
  return <ArticleTemplate page={page} preview={preview} />;
}
