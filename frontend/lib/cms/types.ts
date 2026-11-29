// Shapes returned by the Wagtail CMS API (backend/cms/serializers.py).
// Wagtail is the source of truth; keep these in sync with the serializers.

export type CmsImage = { url: string; width: number; height: number; alt: string };

export type CmsLink = { label: string; href: string; external: boolean };

export type PageCard = {
  id: number;
  type: string;
  title: string;
  path: string;
  intro: string;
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

export type CmsPage = PageCard & {
  hero_image: CmsImage | null;
  body: BodyBlock[];
  seo: {
    title: string;
    description: string;
    canonical: string | null;
    noindex: boolean;
    og_image: string | null;
  };
};
