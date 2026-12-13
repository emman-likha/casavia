import StreamField from "@/components/StreamField/StreamField";
import type { CmsPage } from "@/lib/cms/types";

/** Home layout: the editor's blocks only. The first Hero is the page's H1; without one, a hidden H1 keeps one H1 per page. */
export default function HomeTemplate({ page, preview }: { page: CmsPage; preview?: boolean }) {
  const hasHero = page.body.some((block) => block.type === "hero");
  return (
    <>
      {hasHero ? null : <h1 className="sr-only">{page.title}</h1>}
      <StreamField blocks={page.body} firstHeroIsH1 preview={preview} />
    </>
  );
}
