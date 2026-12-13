import Breadcrumbs from "@/components/Breadcrumbs/Breadcrumbs";
import CmsImage from "@/components/CmsImage/CmsImage";
import StreamField from "@/components/StreamField/StreamField";
import type { CmsPage } from "@/lib/cms/types";
import { formatDate } from "@/lib/formatDate/formatDate";

/** Article layout: breadcrumb, category, H1 title, intro, updated date and reading time, captioned hero image, then the body. */
export default function ArticleTemplate({ page, preview }: { page: CmsPage; preview?: boolean }) {
  const updated = formatDate(page.updated);
  return (
    <article className="pb-16">
      <header className="mx-auto flex max-w-6xl flex-col gap-5 px-4 pt-10 sm:px-10">
        <Breadcrumbs items={page.breadcrumbs} />
        {page.category ? (
          <p data-preview-path={preview ? "category" : undefined} className="text-xs font-semibold uppercase tracking-widest text-[#94421F]">{page.category.label}</p>
        ) : null}
        <h1 data-preview-path={preview ? "title" : undefined} className="max-w-[900px] font-serif text-4xl leading-tight sm:text-5xl">{page.title}</h1>
        {page.intro ? <p data-preview-path={preview ? "intro" : undefined} className="max-w-[900px] text-xl text-stone-700">{page.intro}</p> : null}
        {updated || page.reading_minutes ? (
          <p className="flex flex-wrap gap-4 text-sm text-stone-500">
            {updated ? (
              <span>
                Updated <time dateTime={page.updated ?? undefined}>{updated}</time>
              </span>
            ) : null}
            {page.reading_minutes ? <span>{page.reading_minutes} min read</span> : null}
          </p>
        ) : null}
        {page.hero_image ? (
          <figure className="mt-6" data-preview-path={preview ? "hero_image" : undefined}>
            <CmsImage image={page.hero_image} priority sizes="100vw" className="h-auto w-full rounded-xl object-cover" />
            {page.hero_caption ? <figcaption data-preview-path={preview ? "hero_caption" : undefined} className="mt-3 text-sm text-stone-500">{page.hero_caption}</figcaption> : null}
          </figure>
        ) : null}
      </header>
      <div className="mt-12">
        <StreamField blocks={page.body} preview={preview} />
      </div>
    </article>
  );
}
