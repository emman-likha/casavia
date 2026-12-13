import type { VideoValue } from "@/lib/cms/types";

export default function VideoBlock({ value }: { value: VideoValue }) {
  const { video } = value;
  if (!video) return null;
  return (
    <figure className="mx-auto my-12 max-w-[800px] px-4">
      {video.html ? (
        // Provider embed HTML (YouTube/Vimeo iframe), fetched and cached by Wagtail.
        <div
          data-preview-field="video"
          className="aspect-video overflow-hidden rounded-xl [&>iframe]:h-full [&>iframe]:w-full"
          dangerouslySetInnerHTML={{ __html: video.html }}
        />
      ) : (
        <a data-preview-field="video" href={video.url} rel="noopener" className="text-[#94421F] underline">
          {video.title || "Watch the video"}
        </a>
      )}
      {value.caption ? <figcaption data-preview-field="caption" className="pt-3 text-sm text-stone-500">{value.caption}</figcaption> : null}
    </figure>
  );
}
