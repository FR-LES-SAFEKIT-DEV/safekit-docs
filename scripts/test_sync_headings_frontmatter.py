import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import expand_all_shortcodes as exporter
import sync_headings_frontmatter as sync


class SyncHeadingsTests(unittest.TestCase):
    def test_expanded_nested_headings_update_front_matter_only(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            shortcodes = root / "shortcodes"
            shortcodes.mkdir()
            (shortcodes / "outer.html").write_text(
                '## Introduction {{ .Get "app" }} {#intro}\n'
                '{{ $.Page.RenderString (printf "{{%% inner app=%q %%}}" (.Get "app")) }}',
                encoding="utf-8",
            )
            (shortcodes / "inner.html").write_text(
                '## Configuration, {{ .Get "app" }} {#config}\n',
                encoding="utf-8",
            )
            source = root / "page.md"
            original = (
                '---\ntitle: "Old"\ntopics: "Old"\n---\n'
                '# Page {#page}\n\n{{% outer app="SafeKit" %}}\n'
            )
            source.write_bytes(original.encode("utf-8"))
            expanded = root / "expanded.md"

            with patch.object(sync, "SHORTCODES", shortcodes):
                self.assertEqual(sync.update_file(source, False, expanded)[0], "updated")
                self.assertEqual(source.read_bytes(), original.encode("utf-8"))
                self.assertEqual(sync.update_file(source, True, expanded)[0], "updated")
                actual = source.read_text(encoding="utf-8")
                self.assertIn('title: "Page"\n', actual)
                self.assertIn(
                    'topics: "Introduction SafeKit, Configuration SafeKit"\n'
                    'hashpart: "intro, config"\n',
                    actual,
                )
                self.assertEqual(actual.split("---\n", 2)[2], original.split("---\n", 2)[2])
                self.assertEqual(sync.update_file(source, False, expanded)[0], "unchanged")

    def test_unresolved_shortcode_is_reported_without_writing(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "page.md"
            original = '---\ntitle: "Old"\n---\n# Page\n{{% missing %}}\n'
            source.write_bytes(original.encode("utf-8"))
            with patch.object(sync, "SHORTCODES", root):
                with self.assertRaisesRegex(ValueError, "unexpanded shortcode"):
                    sync.update_file(source, True, root / "expanded.md")
            self.assertEqual(source.read_bytes(), original.encode("utf-8"))

    def test_shortcode_variables_in_nested_headings(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            shortcodes = root / "shortcodes"
            shortcodes.mkdir()
            (shortcodes / "outer.html").write_text(
                '{{- $app := .Get "app" | default "your applications" -}}\n'
                '## Protect {{ $app }} {#outer}\n'
                '{{ $.Page.RenderString (printf "{{%% inner app=%q %%}}" (.Get "app")) }}',
                encoding="utf-8",
            )
            (shortcodes / "inner.html").write_text(
                '{{- $app := .Get "app" | default "your applications" -}}\n'
                '## Cluster {{ $app }} {#inner}\n',
                encoding="utf-8",
            )
            with patch.object(sync, "SHORTCODES", shortcodes):
                for argument, expected in (
                    (' app="Microsoft SQL Server"', "Microsoft SQL Server"),
                    (' app=""', "your applications"),
                    ("", "your applications"),
                ):
                    with self.subTest(argument=argument):
                        source = root / "page.md"
                        source.write_text(
                            f'---\ntitle: "Old"\n---\n# Page\n{{{{% outer{argument} %}}}}\n',
                            encoding="utf-8",
                        )
                        sync.update_file(source, True, root / "expanded.md")
                        actual = source.read_text(encoding="utf-8")
                        self.assertIn(
                            f'topics: "Protect {expected}, Cluster {expected}"\n'
                            'hashpart: "outer, inner"\n',
                            actual,
                        )

    def test_cloud_shortcode_uses_localized_value_only_for_cloud(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "cloud.html").write_text(
                '{{- $app := .Get "app" -}}'
                '{{- if or (not $app) (eq $app "Cloud") -}}'
                '{{- $app = "le cloud" -}}{{- end -}}\n'
                '## Protect {{ $app }} {#cloud}\n'
                '{{ $.Page.RenderString (printf "{{%% inner app=%q %%}}" $app) }}\n',
                encoding="utf-8",
            )
            (root / "inner.html").write_text(
                '{{- $app := .Get "app" | default "your applications" -}}\n'
                '## Cluster {{ $app }} {#inner}\n',
                encoding="utf-8",
            )
            with patch.object(sync, "SHORTCODES", root):
                for argument, expected in (
                    (' app="Cloud"', "le cloud"),
                    (' app="AWS"', "AWS"),
                    ("", "le cloud"),
                ):
                    with self.subTest(argument=argument):
                        source = root / "page.md"
                        source.write_text(
                            f'---\ntitle: "Old"\n---\n# Page\n{{{{% cloud{argument} %}}}}\n',
                            encoding="utf-8",
                        )
                        sync.update_file(source, True, root / "expanded.md")
                        self.assertIn(
                            f'topics: "Protect {expected}, Cluster {expected}"\n',
                            source.read_text(encoding="utf-8"),
                        )

    def test_unresolved_template_expression_in_heading_is_reported(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "unknown.html").write_text(
                "## Protect {{ $unknown }} {#unknown}\n", encoding="utf-8"
            )
            source = root / "page.md"
            original = '---\ntitle: "Old"\n---\n# Page\n{{% unknown %}}\n'
            source.write_bytes(original.encode("utf-8"))
            with patch.object(sync, "SHORTCODES", root):
                with self.assertRaisesRegex(ValueError, "unresolved.*heading"):
                    sync.update_file(source, True, root / "expanded.md")
            self.assertEqual(source.read_bytes(), original.encode("utf-8"))

    def test_export_resolves_variables_in_topics_and_shortcode_body(self):
        examples = (
            (
                '{{% insert-safekit-solution-mirror-2-en app="Microsoft SQL Server" '
                'guide="/guide/" img="/image.jpg" %}}',
                "Microsoft SQL Server",
                "How does the SafeKit mirror cluster work for Microsoft SQL Server?",
            ),
            (
                '{{% insert-safekit-solution-mirror-cloud-fr app="Cloud" '
                'guide="/guide/" img="/image.jpg" %}}',
                "le cloud",
                "Comment fonctionne le cluster mirror SafeKit pour le cloud ?",
            ),
            (
                "{{% insert-safekit-mirror-fr %}}",
                "vos applications critiques",
                "Comment fonctionne le cluster mirror SafeKit pour vos applications critiques ?",
            ),
        )
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            for shortcode, expected, heading in examples:
                with self.subTest(shortcode=shortcode):
                    source = root / "page.md"
                    source.write_text(
                        f'---\ntitle: "Page"\ntopics: "Old"\n---\n# Page\n{shortcode}\n',
                        encoding="utf-8",
                    )
                    output = root / "expanded.md"
                    exporter.expand_file(source, output, sync.SHORTCODES)
                    expanded = output.read_text(encoding="utf-8")
                    topics = next(line for line in expanded.splitlines() if line.startswith("topics:"))
                    self.assertIn(heading, topics)
                    self.assertIn(heading, expanded.split("---", 2)[2])
                    self.assertIn(expected, expanded)
                    self.assertNotIn("{{", expanded)


if __name__ == "__main__":
    unittest.main()
