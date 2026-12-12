import Link from "next/link";

import CmsImage from "@/components/CmsImage/CmsImage";
import type { PageCard } from "@/lib/cms/types";
import { formatDate } from "@/lib/formatDate/formatDate";

type Props = { guide: PageCard; headingLevel?: 2 | 3 };

/** A guide teaser: image, category, title (the whole card is clickable), intro and updated date. */
export default function GuideCard({ guide, headingLevel = 3 }: Props) {
  const Heading = `h${headingLevel}` as const;
  const updated = formatDate(guide.updated);
  return (
    <article className="relative flex flex-col overflow-hidden rounded-sm border border-stone-200 bg-white transition-shadow hover:shadow-lg focus-within:outline-3 focus-within:outline-stone-900">
      <CmsImage image={guide.image} className="aspect-[3/2] w-full object-cover" sizes="(min-width: 1024px) 33vw, 100vw" />
      <div className="flex flex-1 flex-col gap-2 p-5">
        {guide.category ? (
          <p className="text-xs font-semibold uppercase tracking-widest text-[#94421F]">{guide.category.label}</p>
        ) : null}
        <Heading className="font-serif text-xl leading-snug">
          <Link href={guide.path} className="after:absolute after:inset-0 hover:underline focus:outline-none">
            {guide.title}
          </Link>
        </Heading>
        {guide.intro ? <p className="line-clamp-2 text-base text-stone-600">{guide.intro}</p> : null}
        {updated ? (
          <p className="mt-auto pt-2 text-sm text-stone-500">
            Updated <time dateTime={guide.updated ?? undefined}>{updated}</time>
          </p>
        ) : null}
      </div>
    </article>
  );
}
