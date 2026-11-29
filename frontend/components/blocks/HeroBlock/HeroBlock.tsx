import CmsImage from "@/components/CmsImage/CmsImage";
import CmsLink from "@/components/CmsLink/CmsLink";
import type { HeroValue } from "@/lib/cms/types";

type Props = { value: HeroValue; headingLevel: 1 | 2 };

export default function HeroBlock({ value, headingLevel }: Props) {
  const Heading = `h${headingLevel}` as const;
  return (
    <section className="mx-auto max-w-6xl px-4 py-16 sm:px-10">
      {value.eyebrow ? (
        <p className="text-xs font-semibold uppercase tracking-widest text-[#94421F]">{value.eyebrow}</p>
      ) : null}
      <Heading className="mt-6 max-w-[15em] font-serif text-4xl leading-tight text-balance sm:text-6xl">
        {value.headline}
        {value.headline_emphasis ? (
          <>
            {" "}
            <em className="font-normal text-[#94421F]">{value.headline_emphasis}</em>
          </>
        ) : null}
      </Heading>
      <div className="mt-10 flex flex-wrap items-center justify-between gap-8 border-t border-stone-300 pt-7">
        {value.value_proposition ? <p className="max-w-[34em] text-xl text-stone-700">{value.value_proposition}</p> : null}
        <div className="flex flex-wrap gap-3">
          <CmsLink link={value.primary_cta} className="btn btn-primary" />
          <CmsLink link={value.secondary_cta} className="btn btn-secondary" />
        </div>
      </div>
      <CmsImage image={value.image} priority sizes="100vw" className="mt-10 h-auto w-full rounded-sm object-cover" />
    </section>
  );
}
