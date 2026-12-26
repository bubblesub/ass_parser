"""Round-trip tests for ASS tag escaping."""

import pytest

from ass_parser.util import escape_ass_tag, unescape_ass_tag


@pytest.mark.parametrize("text", [r"\[music\]", r"\{text\}", r"\\[", r"{\b1}"])
def test_escape_round_trip(text: str) -> None:
    assert unescape_ass_tag(escape_ass_tag(text)) == text
