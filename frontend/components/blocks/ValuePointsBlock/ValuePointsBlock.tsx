import CmsImage from "@/components/CmsImage/CmsImage";
import type { ValuePointsValue } from "@/lib/cms/types";

export default function ValuePointsBlock({ value }: { value: ValuePointsValue }) {
  return (
    <section className="mx-auto max-w-6xl px-4 py-14 sm:px-10">
      <h2 data-preview-field="heading" className="font-serif text-3xl sm:text-4xl">{value.heading}</h2>
      {value.intro ? <p data-preview-field="intro" className="mt-4 max-w-2xl text-lg text-stone-700">{value.intro}</p> : null}
      <ol data-preview-field="items" className="mt-9 grid gap-12 md:grid-cols-3">
        {value.items.map((item, index) => (
          <li key={item.title} className="flex flex-col gap-3 border-t border-stone-300 pt-6">
            {item.icon ? (
              <CmsImage image={item.icon} className="h-12 w-12 object-contain" />
            ) : (
              <span className="font-serif text-xl italic text-[#94421F]">{String(index + 1).padStart(2, "0")}</span>
            )}
            <h3 className="font-serif text-2xl">{item.title}</h3>
            <p className="text-stone-700">{item.text}</p>
          </li>
        ))}
      </ol>
    </section>
  );
}
