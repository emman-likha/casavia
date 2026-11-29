/** Rich text from Wagtail editors (trusted HTML; internal links already expanded by the API). */
export default function RichTextBlock({ value }: { value: string }) {
  if (!value) return null;
  return <div className="rich-text mx-auto max-w-[640px] px-4" dangerouslySetInnerHTML={{ __html: value }} />;
}
