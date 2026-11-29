import Link from "next/link";

/** Shown for URLs that have no published page in Wagtail. */
export default function NotFound() {
  return (
    <section className="mx-auto flex max-w-2xl flex-col items-center gap-6 px-4 py-28 text-center">
      <p className="font-serif text-8xl text-[#F0D5C7]" aria-hidden="true">
        404
      </p>
      <h1 className="font-serif text-4xl">We couldn&apos;t find that page</h1>
      <p className="text-lg text-stone-700">It may have moved, or the link may be out of date.</p>
      <Link href="/" className="btn btn-primary">
        Go to the home page
      </Link>
    </section>
  );
}
