from cms.blocks import PAGE_BLOCKS, RICH_TEXT_FEATURES

BLOCK_NAMES = [
    "hero",
    "featured_guides",
    "value_points",
    "cta_band",
    "related_guides",
    "enquiry_form",
    "rich_text",
    "image",
    "video",
    "quote",
]


def test_page_blocks_names_and_order():
    assert [name for name, _ in PAGE_BLOCKS] == BLOCK_NAMES


def test_rich_text_uses_design_features():
    rich_text = dict(PAGE_BLOCKS)["rich_text"]
    assert rich_text.features == RICH_TEXT_FEATURES
