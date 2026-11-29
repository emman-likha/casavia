from cms.blocks import RICH_TEXT_FEATURES


def test_rich_text_features_match_design():
    assert RICH_TEXT_FEATURES == ["h2", "h3", "h4", "bold", "italic", "link", "ol", "ul", "hr"]


def test_rich_text_features_exclude_h1():
    assert "h1" not in RICH_TEXT_FEATURES
