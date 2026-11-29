/** Turn the optional catch-all route segments into a CMS path: [] → "/", ["a", "b"] → "/a/b". */
export function pathFromSlug(slug: string[] | undefined): string {
  if (!slug || slug.length === 0) return "/";
  return `/${slug.map((segment) => decodeURIComponent(segment)).join("/")}`;
}
