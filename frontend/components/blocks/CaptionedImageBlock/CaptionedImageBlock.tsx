import CmsImage from "@/components/CmsImage/CmsImage";
import type { CaptionedImageValue } from "@/lib/cms/types";

export default function CaptionedImageBlock({ value }: { value: CaptionedImageValue }) {
  if (!value.image) return null;
  return (
    <figure className="mx-auto my-12 max-w-[800px] px-4">
      <CmsImage previewField="image" image={value.image} sizes="(min-width: 800px) 800px, 100vw" className="h-auto w-full rounded-xl" />
      {value.caption ? <figcaption data-preview-field="caption" className="pt-3 text-sm text-stone-500">{value.caption}</figcaption> : null}
    </figure>
  );
}
