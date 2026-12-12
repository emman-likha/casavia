/**
 * Link to one view of the Guides listing, e.g. guidesHref("/guides", { category: "buying", page: 2 })
 * → "/guides?category=buying&page=2". Page 1 and "all categories" are left out of the URL.
 */
export function guidesHref(basePath: string, { category = "", page = 1 }: { category?: string; page?: number } = {}) {
  const params = new URLSearchParams();
  if (category) params.set("category", category);
  if (page > 1) params.set("page", String(page));
  const query = params.toString();
  return query ? `${basePath}?${query}` : basePath;
}
