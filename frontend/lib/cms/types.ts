// Shapes returned by the Wagtail CMS API (backend/cms/serializers.py).
// Wagtail is the source of truth; keep these in sync with the serializers.

export type CmsImage = { url: string; width: number; height: number; alt: string };

export type CmsLink = { label: string; href: string; external: boolean };
export type NavigationLink = Pick<CmsLink, "label" | "href"> & { edit_path?: string };
export type NavbarSettings = {
  brand: string;
  sticky?: boolean;
  links: NavigationLink[];
  primary_action: NavigationLink | null;
  locale_label: string;
  locale_links: NavigationLink[];
};
export type FooterSettings = {
  description: string;
  email: string;
  phone: string;
  address: string;
  explore_links: NavigationLink[];
  topic_links: NavigationLink[];
  social_links: NavigationLink[];
  legal_links: NavigationLink[];
};
export type SiteNavigation = { navbar: NavbarSettings; footer: FooterSettings };

export type Category = { value: string; label: string };

export type PageCard = {
  id: number;
  type: string;
  title: string;
  path: string;
  intro: string;
  category: Category | null;
  image: CmsImage | null;
  updated: string | null;
};

export type PageSummary = Pick<PageCard, "path" | "title" | "type" | "updated">;

export type HeroValue = {
  eyebrow: string;
  image: CmsImage | null;
  headline: string;
  headline_emphasis: string;
  value_proposition: string;
  primary_cta: CmsLink | null;
  secondary_cta: CmsLink | null;
};

export type FeaturedGuidesValue = {
  heading: string;
  featured_guide: PageCard | null;
  mode: "latest" | "manual";
  /** Where "latest" guides come from: the whole site, this page's articles, or source_page's. */
  source: "all" | "page" | "chosen";
  source_page: PageCard | null;
  guides: PageCard[];
  count: number;
  view_all: CmsLink | null;
};

export type ValuePointsValue = {
  heading: string;
  intro: string;
  items: { icon: CmsImage | null; title: string; text: string }[];
};

export type CtaBandValue = {
  variant: "enquiry" | "newsletter";
  eyebrow: string;
  heading: string;
  text: string;
  button_label: string;
  button_link: CmsLink | null;
  note: string;
  note_link: CmsLink | null;
};

export type RelatedGuidesValue = { heading: string; guides: PageCard[] };

export type EnquiryFormValue = { heading: string; intro: string; success_message: string };

export type CaptionedImageValue = { image: CmsImage | null; caption: string };

export type CmsEmbed = {
  url: string;
  html: string | null;
  width: number | null;
  height: number | null;
  title: string;
};

export type VideoValue = { video: CmsEmbed | null; caption: string };

export type QuoteValue = { quote: string; attribution: string };

type Block<T extends string, V> = { type: T; id: string; value: V };

export type BodyBlock =
  | Block<"hero", HeroValue>
  | Block<"featured_guides", FeaturedGuidesValue>
  | Block<"value_points", ValuePointsValue>
  | Block<"cta_band", CtaBandValue>
  | Block<"related_guides", RelatedGuidesValue>
  | Block<"enquiry_form", EnquiryFormValue>
  | Block<"rich_text", string>
  | Block<"image", CaptionedImageValue>
  | Block<"video", VideoValue>
  | Block<"quote", QuoteValue>;

export type Breadcrumb = { title: string; path: string };

export type CmsPage = PageCard & {
  hero_image: CmsImage | null;
  hero_caption: string;
  /** Estimated reading time, articles only. */
  reading_minutes: number | null;
  /** Home first; the last item is the current page (or an article's category). */
  breadcrumbs: Breadcrumb[];
  body: BodyBlock[];
  seo: {
    title: string;
    description: string;
    canonical: string | null;
    noindex: boolean;
    og_image: string | null;
  };
};

/** One page of the Guides listing (GET /api/cms/guides). */
export type GuidesListing = {
  items: PageCard[];
  total: number;
  page: number;
  pages: number;
  category: string;
  categories: Category[];
};
