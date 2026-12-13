import GuideCard from "@/components/GuideCard/GuideCard";
import type { RelatedGuidesValue } from "@/lib/cms/types";

export default function RelatedGuidesBlock({ value }: { value: RelatedGuidesValue }) {
  if (value.guides.length === 0) return null;
  return (
    <section className="mx-auto max-w-6xl px-4 py-14 sm:px-10">
      <h2 data-preview-field="heading" className="mb-8 font-serif text-3xl">{value.heading}</h2>
      <div data-preview-field="guides" className="grid gap-8 sm:grid-cols-2 lg:grid-cols-3">
        {value.guides.map((guide) => (
          <GuideCard key={guide.id} guide={guide} />
        ))}
      </div>
    </section>
  );
}
