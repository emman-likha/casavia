import type { EnquiryFormValue } from "@/lib/cms/types";

/**
 * Editors control the copy; the fields are fixed by the design brief.
 * Sending is not built yet, so the submit button stays disabled.
 */
export default function EnquiryFormBlock({ value }: { value: EnquiryFormValue }) {
  return (
    <section className="mx-auto max-w-2xl px-4 py-14">
      <h2 data-preview-field="heading" className="font-serif text-3xl">{value.heading}</h2>
      {value.intro ? <p data-preview-field="intro" className="mt-3 text-lg text-stone-700">{value.intro}</p> : null}
      <form className="mt-8 grid gap-5">
        <label className="field">
          Name
          <input name="name" autoComplete="name" className="input" />
        </label>
        <label className="field">
          Email
          <input type="email" name="email" autoComplete="email" className="input" />
        </label>
        <div className="grid grid-cols-[8rem_1fr] gap-2">
          <label className="field">
            Country code
            <input name="country_code" autoComplete="tel-country-code" placeholder="+44" className="input" />
          </label>
          <label className="field">
            Phone
            <input type="tel" name="phone" autoComplete="tel-national" className="input" />
          </label>
        </div>
        <label className="field">
          Message
          <textarea name="message" rows={5} className="input" />
        </label>
        <button type="submit" className="btn btn-primary justify-self-start" disabled>
          Send enquiry
        </button>
      </form>
    </section>
  );
}
