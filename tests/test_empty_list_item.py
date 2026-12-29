"""Tests for empty sequence item formatting."""

from pre_commit_hooks.yamlfmt import Formatter


def test_empty_list_item_has_no_trailing_whitespace(tmp_path):
    """Empty list items should not gain trailing spaces (#56)."""
    yaml_file = tmp_path / "empty_item.yaml"
    yaml_file.write_text("a:\n  -\n", encoding="utf-8")

    Formatter(mapping=2, sequence=4, offset=2, explicit_start=False).format(
        str(yaml_file),
    )

    text = yaml_file.read_text(encoding="utf-8")
    assert "  - \n" not in text
    assert "  -\n" in text or text.rstrip().endswith("-")
    for line in text.splitlines():
        assert line == line.rstrip(" \t")
