import Link from "next/link";

import Breadcrumbs from "@/components/Breadcrumbs/Breadcrumbs";
import GuideCard from "@/components/GuideCard/GuideCard";
import StreamField from "@/components/StreamField/StreamField";
import type { CmsPage, GuidesListing } from "@/lib/cms/types";
import { guidesHref } from "@/lib/guidesHref/guidesHref";

type Props = { page: CmsPage; listing: GuidesListing; preview?: boolean };

const chip = "rounded-sm border px-4 py-2 text-sm transition-colors focus-visible:outline-3 focus-visible:outline-stone-900";
const chipOff = `${chip} border-stone-300 bg-white text-stone-800 hover:border-stone-900`;
const chipOn = `${chip} border-stone-900 bg-stone-900 text-white`;

/** Guides listing: breadcrumb, H1, intro, category chips, the card grid, pagination, then the body blocks. */
export default function GuidesTemplate({ page, listing, preview }: Props) {
  const base = page.path;
  const chips = [{ value: "", label: "All guides" }, ...listing.categories];
  const pages = Array.from({ length: listing.pages }, (_, index) => index + 1);
  return (
    <div className="pb-16">
      <header className="mx-auto flex max-w-6xl flex-col gap-5 px-4 pt-10 sm:px-10">
        <Breadcrumbs items={page.breadcrumbs} />
        <h1 data-preview-path={preview ? "title" : undefined} className="font-serif text-4xl leading-tight sm:text-5xl">{page.title}</h1>
        {page.intro ? <p data-preview-path={preview ? "intro" : undefined} className="max-w-[640px] text-lg text-stone-700">{page.intro}</p> : null}
        <nav aria-label="Filter guides by topic">
          <ul className="flex flex-wrap gap-3">
            {chips.map((item) => {
              const active = item.value === listing.category;
              return (
                <li key={item.value || "all"}>
                  <Link
                    href={guidesHref(base, { category: item.value })}
                    aria-current={active ? "page" : undefined}
                    className={active ? chipOn : chipOff}
                  >
                    {item.label}
                  </Link>
                </li>
              );
            })}
          </ul>
        </nav>
      </header>

      <section aria-label="Guides" className="mx-auto max-w-6xl px-4 pt-10 sm:px-10">
        {listing.items.length > 0 ? (
          <div className="grid gap-8 sm:grid-cols-2 lg:grid-cols-3">
            {listing.items.map((guide) => (
              <GuideCard key={guide.id} guide={guide} headingLevel={2} />
            ))}
          </div>
        ) : (
          <p className="text-lg text-stone-600">
            No guides on this topic yet.{" "}
            <Link href={base} className="font-semibold text-[#94421F] underline">
              See all guides
            </Link>
          </p>
        )}

        {listing.pages > 1 ? (
          <nav aria-label="Pagination" className="mt-12 flex flex-wrap items-center justify-center gap-2 text-sm">
            {listing.page > 1 ? (
              <Link href={guidesHref(base, { category: listing.category, page: listing.page - 1 })} className="px-3 py-2 hover:underline">
                Previous
              </Link>
            ) : null}
            {pages.map((number) =>
              number === listing.page ? (
                <span key={number} aria-current="page" className="rounded-sm bg-stone-900 px-3 py-2 text-white">
                  {number}
                </span>
              ) : (
                <Link
                  key={number}
                  href={guidesHref(base, { category: listing.category, page: number })}
                  className="rounded-sm px-3 py-2 hover:bg-stone-200"
                  aria-label={`Page ${number}`}
                >
                  {number}
                </Link>
              ),
            )}
            {listing.page < listing.pages ? (
              <Link href={guidesHref(base, { category: listing.category, page: listing.page + 1 })} className="px-3 py-2 hover:underline">
                Next
              </Link>
            ) : null}
          </nav>
        ) : null}
      </section>

      {page.body.length > 0 ? (
        <div className="mt-12">
          <StreamField blocks={page.body} preview={preview} />
        </div>
      ) : null}
    </div>
  );
}
