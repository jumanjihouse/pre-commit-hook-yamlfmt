"""Tests for pre_commit_hooks.yamlfmt."""

import os

from pre_commit_hooks.yamlfmt import Formatter


def test_unchanged_file_is_not_rewritten(tmp_path):
    """Do not rewrite a YAML file when formatting produces no changes."""
    yaml_file = tmp_path / "formatted.yaml"
    yaml_file.write_text(
        "---\na: 1\nb:\n    - item1\n    - item2\n",
        encoding="utf-8",
    )

    formatter = Formatter(mapping=4, sequence=6, offset=4)
    formatter.format(str(yaml_file))

    past_time = 1_000_000
    os.utime(yaml_file, (past_time, past_time))

    formatter.format(str(yaml_file))

    assert yaml_file.stat().st_mtime == past_time


def test_changed_file_is_rewritten(tmp_path):
    """Rewrite a YAML file when formatting changes its content."""
    yaml_file = tmp_path / "unformatted.yaml"
    yaml_file.write_text("a: 1\nb:\n- item1\n", encoding="utf-8")

    formatter = Formatter(mapping=4, sequence=6, offset=4)
    formatter.format(str(yaml_file))

    expected = "---\na: 1\nb:\n    - item1\n"
    assert yaml_file.read_text(encoding="utf-8") == expected


def test_write_file_to_different_destination(tmp_path):
    """Write content when write_file targets another path than parse_file."""
    src = tmp_path / "src.yaml"
    dst = tmp_path / "dst.yaml"
    content = "---\na: 1\n"
    src.write_text(content, encoding="utf-8")

    formatter = Formatter()
    formatter.parse_file(str(src))
    formatter.write_file(str(dst))

    assert dst.read_text(encoding="utf-8") == content
