import type { QuoteValue } from "@/lib/cms/types";

export default function QuoteBlock({ value }: { value: QuoteValue }) {
  return (
    <figure className="mx-auto my-14 max-w-[640px] px-4">
      <blockquote data-preview-field="quote" className="border-t-[3px] border-[#B4532A] pt-7 font-serif text-2xl italic leading-snug">
        <p>{value.quote}</p>
      </blockquote>
      {value.attribution ? (
        <figcaption data-preview-field="attribution" className="mt-3 text-sm text-stone-500">
          <cite className="not-italic">{value.attribution}</cite>
        </figcaption>
      ) : null}
    </figure>
  );
}
