import Image from "next/image";

import type { CmsImage as CmsImageValue } from "@/lib/cms/types";

type Props = { image: CmsImageValue | null; className?: string; sizes?: string; priority?: boolean; previewField?: string };

/**
 * An image rendition from Wagtail. Wagtail already resized it, so Next.js serves the
 * URL as-is (unoptimized): its optimizer can't reach "localhost:8000" from inside Docker.
 */
export default function CmsImage({ image, className, sizes, priority, previewField }: Props) {
  if (!image) return null;
  return (
    <Image
      src={image.url}
      alt={image.alt}
      width={image.width}
      height={image.height}
      sizes={sizes}
      priority={priority}
      className={className}
      data-preview-field={previewField}
      unoptimized
    />
  );
}
