import CmsLink from "@/components/CmsLink/CmsLink";
import type { CtaBandValue } from "@/lib/cms/types";

export default function CtaBandBlock({ value }: { value: CtaBandValue }) {
  return (
    <section className="mx-auto max-w-6xl px-4 py-10 sm:px-10">
      <div className="grid items-center gap-10 rounded-sm bg-stone-100 p-8 sm:p-16 md:grid-cols-2">
        <div className="flex flex-col gap-3">
          {value.eyebrow ? (
            <p data-preview-field="eyebrow" className="text-xs font-semibold uppercase tracking-widest text-[#94421F]">{value.eyebrow}</p>
          ) : null}
          <h2 data-preview-field="heading" className="font-serif text-3xl sm:text-4xl">{value.heading}</h2>
          {value.text ? <p data-preview-field="text" className="text-lg text-stone-700">{value.text}</p> : null}
        </div>
        <div className="flex flex-col gap-3">
          {value.variant === "newsletter" ? (
            // Sending is not wired up yet (no newsletter service chosen), so the button stays disabled.
            <form data-preview-field="button_label" className="flex flex-wrap items-end gap-3">
              <label className="flex min-w-0 flex-1 flex-col gap-1.5 font-semibold">
                Email address
                <input type="email" name="email" autoComplete="email" placeholder="you@example.com" className="input" />
              </label>
              <button type="submit" className="btn btn-primary" disabled>
                {value.button_label}
              </button>
            </form>
          ) : (
            <CmsLink previewField="button_link" link={value.button_link} className="btn btn-primary self-start">
              <span data-preview-field="button_label">{value.button_label}</span>
            </CmsLink>
          )}
          {value.note || value.note_link ? (
            <p data-preview-field="note" className="text-sm text-stone-500">
              {value.note} <CmsLink previewField="note_link" link={value.note_link} className="text-[#94421F] underline" />
            </p>
          ) : null}
        </div>
      </div>
    </section>
  );
}
