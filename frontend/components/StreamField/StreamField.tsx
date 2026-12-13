import CaptionedImageBlock from "@/components/blocks/CaptionedImageBlock/CaptionedImageBlock";
import CtaBandBlock from "@/components/blocks/CtaBandBlock/CtaBandBlock";
import EnquiryFormBlock from "@/components/blocks/EnquiryFormBlock/EnquiryFormBlock";
import FeaturedGuidesBlock from "@/components/blocks/FeaturedGuidesBlock/FeaturedGuidesBlock";
import HeroBlock from "@/components/blocks/HeroBlock/HeroBlock";
import QuoteBlock from "@/components/blocks/QuoteBlock/QuoteBlock";
import RelatedGuidesBlock from "@/components/blocks/RelatedGuidesBlock/RelatedGuidesBlock";
import RichTextBlock from "@/components/blocks/RichTextBlock/RichTextBlock";
import ValuePointsBlock from "@/components/blocks/ValuePointsBlock/ValuePointsBlock";
import VideoBlock from "@/components/blocks/VideoBlock/VideoBlock";
import type { BodyBlock } from "@/lib/cms/types";

type Props = { blocks: BodyBlock[]; firstHeroIsH1?: boolean; preview?: boolean };

/** Render a Wagtail StreamField: one component per block type, in the editor's order. */
export default function StreamField({ blocks, firstHeroIsH1 = false, preview = false }: Props) {
  const firstHeroId = firstHeroIsH1 ? blocks.find((block) => block.type === "hero")?.id : undefined;
  return (
    <>
      {blocks.map((block) => {
        switch (block.type) {
          case "hero":
            return <HeroBlock key={block.id} value={block.value} headingLevel={block.id === firstHeroId ? 1 : 2} />;
          case "featured_guides":
            return <FeaturedGuidesBlock key={block.id} value={block.value} />;
          case "value_points":
            return <ValuePointsBlock key={block.id} value={block.value} />;
          case "cta_band":
            return <CtaBandBlock key={block.id} value={block.value} />;
          case "related_guides":
            return <RelatedGuidesBlock key={block.id} value={block.value} />;
          case "enquiry_form":
            return <EnquiryFormBlock key={block.id} value={block.value} />;
          case "rich_text":
            return <RichTextBlock key={block.id} value={block.value} />;
          case "image":
            return <CaptionedImageBlock key={block.id} value={block.value} />;
          case "video":
            return <VideoBlock key={block.id} value={block.value} />;
          case "quote":
            return <QuoteBlock key={block.id} value={block.value} />;
          default:
            // A block added in Wagtail before the frontend knows it: skip it instead of crashing.
            return null;
        }
      }).map((element, index) => preview && element ? (
        <div key={blocks[index].id || index} data-preview-path={`body.${blocks[index].id || "new"}:${index}`}>
          {element}
        </div>
      ) : element)}
    </>
  );
}
