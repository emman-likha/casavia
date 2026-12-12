import Link from "next/link";

import type { Breadcrumb } from "@/lib/cms/types";

/** The trail from Home to the current page. Every item is a link; the last one is the current location. */
export default function Breadcrumbs({ items }: { items: Breadcrumb[] }) {
  if (items.length === 0) return null;
  return (
    <nav aria-label="Breadcrumb">
      <ol className="flex flex-wrap gap-2 text-sm text-stone-500">
        {items.map((item, index) => {
          const last = index === items.length - 1;
          return (
            <li key={`${item.path}-${index}`}>
              {index > 0 ? (
                <span aria-hidden="true" className="mr-2 text-stone-400">
                  /
                </span>
              ) : null}
              <Link
                href={item.path}
                aria-current={last ? "page" : undefined}
                className={last ? "font-medium text-stone-900 hover:underline" : "text-stone-700 hover:underline"}
              >
                {item.title}
              </Link>
            </li>
          );
        })}
      </ol>
    </nav>
  );
}
