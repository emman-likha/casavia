import ArticleTemplate from "@/components/ArticleTemplate/ArticleTemplate";
import HomeTemplate from "@/components/HomeTemplate/HomeTemplate";
import type { CmsPage } from "@/lib/cms/types";

/** Pick the layout for a Wagtail page type. New page types fall back to the article layout. */
export default function PageTemplate({ page }: { page: CmsPage }) {
  return page.type === "home" ? <HomeTemplate page={page} /> : <ArticleTemplate page={page} />;
}
