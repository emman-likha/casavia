import CmsLink from "@/components/CmsLink/CmsLink";
import GuideCard from "@/components/GuideCard/GuideCard";
import type { FeaturedGuidesValue } from "@/lib/cms/types";

export default function FeaturedGuidesBlock({ value }: { value: FeaturedGuidesValue }) {
  if (!value.featured_guide && value.guides.length === 0) return null;
  return (
    <section className="mx-auto max-w-6xl px-4 py-14 sm:px-10">
      <div className="mb-8 flex flex-wrap items-end justify-between gap-4">
        <h2 data-preview-field="heading" className="font-serif text-3xl sm:text-4xl">{value.heading}</h2>
        <CmsLink previewField="view_all" link={value.view_all} className="font-semibold text-[#94421F] hover:underline" />
      </div>
      {value.featured_guide ? (
        <div data-preview-field="featured_guide" className="mb-8">
          <GuideCard guide={value.featured_guide} />
        </div>
      ) : null}
      <div data-preview-field={value.mode === "latest" ? "source" : "guides"} className="grid gap-8 sm:grid-cols-2 lg:grid-cols-3">
        {value.guides.map((guide) => (
          <GuideCard key={guide.id} guide={guide} />
        ))}
      </div>
    </section>
  );
}
