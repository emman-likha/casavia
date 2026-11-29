import type { VideoValue } from "@/lib/cms/types";

export default function VideoBlock({ value }: { value: VideoValue }) {
  const { video } = value;
  if (!video) return null;
  return (
    <figure className="mx-auto my-12 max-w-[800px] px-4">
      {video.html ? (
        // Provider embed HTML (YouTube/Vimeo iframe), fetched and cached by Wagtail.
        <div
          className="aspect-video overflow-hidden rounded-xl [&>iframe]:h-full [&>iframe]:w-full"
          dangerouslySetInnerHTML={{ __html: video.html }}
        />
      ) : (
        <a href={video.url} rel="noopener" className="text-[#94421F] underline">
          {video.title || "Watch the video"}
        </a>
      )}
      {value.caption ? <figcaption className="pt-3 text-sm text-stone-500">{value.caption}</figcaption> : null}
    </figure>
  );
}
