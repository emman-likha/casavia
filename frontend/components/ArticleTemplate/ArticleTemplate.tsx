import Link from "next/link";

import CmsImage from "@/components/CmsImage/CmsImage";
import StreamField from "@/components/StreamField/StreamField";
import type { CmsPage } from "@/lib/cms/types";
import { formatDate } from "@/lib/formatDate/formatDate";

/** Article layout: breadcrumb, H1 title, intro, updated date, wide hero image, then the body blocks. */
export default function ArticleTemplate({ page }: { page: CmsPage }) {
  const updated = formatDate(page.updated);
  return (
    <article className="pb-16">
      <header className="mx-auto flex max-w-6xl flex-col gap-5 px-4 pt-10 sm:px-10">
        <nav aria-label="Breadcrumb">
          <ol className="flex flex-wrap gap-2 text-sm text-stone-500">
            <li>
              <Link href="/" className="text-stone-700 hover:underline">
                Home
              </Link>
            </li>
            <li aria-current="page" className="font-medium text-stone-900">
              <span aria-hidden="true" className="mr-2 text-stone-400">
                /
              </span>
              {page.title}
            </li>
          </ol>
        </nav>
        <h1 className="max-w-[900px] font-serif text-4xl leading-tight sm:text-5xl">{page.title}</h1>
        {page.intro ? <p className="max-w-[900px] text-xl text-stone-700">{page.intro}</p> : null}
        {updated ? (
          <p className="text-sm text-stone-500">
            Updated <time dateTime={page.updated ?? undefined}>{updated}</time>
          </p>
        ) : null}
        <CmsImage image={page.hero_image} priority sizes="100vw" className="mt-6 h-auto w-full rounded-xl object-cover" />
      </header>
      <div className="mt-12">
        <StreamField blocks={page.body} />
      </div>
    </article>
  );
}
