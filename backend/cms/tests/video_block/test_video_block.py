import pytest
from wagtail.blocks import StructBlockValidationError
from wagtail.embeds.blocks import EmbedBlock

from cms.blocks import VideoBlock


def test_video_child_is_an_embed_block():
    assert isinstance(VideoBlock().child_blocks["video"], EmbedBlock)


def test_empty_video_is_invalid():
    # Only the empty case: cleaning a real URL would fetch oEmbed over the network.
    block = VideoBlock()
    with pytest.raises(StructBlockValidationError) as exc:
        block.clean(block.to_python({"video": None, "caption": ""}))
    assert "video" in exc.value.block_errors
