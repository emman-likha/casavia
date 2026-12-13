import Link from "next/link";
import type { ReactNode } from "react";

import type { CmsLink as CmsLinkValue } from "@/lib/cms/types";

type Props = { link: CmsLinkValue | null; className?: string; children?: ReactNode; previewField?: string };

/** A link from the CMS: internal pages use Next.js routing, external URLs a plain anchor. */
export default function CmsLink({ link, className, children, previewField }: Props) {
  if (!link) return null;
  const label = children ?? link.label;
  if (link.external) {
    return (
      <a href={link.href} className={className} rel="noopener" data-preview-field={previewField}>
        {label}
      </a>
    );
  }
  return (
    <Link href={link.href} className={className} data-preview-field={previewField}>
      {label}
    </Link>
  );
}
