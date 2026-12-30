"""Unit tests for tools/check-links.py: run with `python3 -m unittest discover tools/tests`."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

_SPEC = importlib.util.spec_from_file_location(
    "check_links", Path(__file__).resolve().parent.parent / "check-links.py"
)
check_links = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(check_links)


def anchors_of(content: str) -> set[str]:
    with tempfile.TemporaryDirectory() as d:
        page = Path(d) / "page.mdx"
        page.write_text(content, encoding="utf-8")
        return check_links.extract_anchors(page)


class SlugifyTest(unittest.TestCase):
    def test_keeps_slash_and_ampersand(self):
        self.assertEqual(check_links.slugify("OTLP / OpenTelemetry Configuration"), "otlp-/-opentelemetry-configuration")
        self.assertEqual(check_links.slugify("OTLP / OpenTelemetry 配置"), "otlp-/-opentelemetry-配置")
        self.assertEqual(check_links.slugify("ModelProvider & Tool Position Configuration"), "modelprovider-&-tool-position-configuration")

    def test_still_strips_other_ascii_punctuation(self):
        self.assertEqual(check_links.slugify("Agent (New)"), "agent-new")
        self.assertEqual(check_links.slugify("Step 1: Install"), "step-1-install")

    def test_keeps_full_width_punctuation(self):
        self.assertEqual(check_links.slugify("步骤一：安装"), "步骤一：安装")


class HeadingAnchorTest(unittest.TestCase):
    def test_indented_heading_inside_tab(self):
        content = '<Tabs>\n  <Tab title="New Agent" id="new-agent">\n\n  ## Declare Its Outputs\n\n  </Tab>\n</Tabs>\n'
        self.assertIn("declare-its-outputs", anchors_of(content))

    def test_indented_code_comment_is_not_a_heading(self):
        content = '<Tab title="Shell">\n\n  ```bash\n  # Install the CLI\n  ```\n\n</Tab>\n'
        self.assertNotIn("install-the-cli", anchors_of(content))

    def test_tilde_fence_preserves_inline_code_in_real_heading(self):
        content = "~~~bash\n# Example\n~~~\n## Install `Dify`\n"
        self.assertEqual(anchors_of(content), {"install-dify"})

    def test_shorter_fence_does_not_end_example(self):
        content = "````md\n```bash\n# Example\n```\n````\n## Install\n"
        self.assertEqual(anchors_of(content), {"install"})

    def test_top_level_heading_with_slash(self):
        self.assertIn("otlp-/-opentelemetry-configuration", anchors_of("### OTLP / OpenTelemetry Configuration\n"))


class ComponentAnchorTest(unittest.TestCase):
    def test_accordion_titles_follow_their_own_rule(self):
        content = (
            '<Accordion title="OceanBase / seekdb">\nx\n</Accordion>\n'
            '<Accordion title="Form & Workflow Apps">\nx\n</Accordion>\n'
        )
        anchors = anchors_of(content)
        self.assertIn("oceanbase-seekdb", anchors)
        self.assertIn("form-and-workflow-apps", anchors)
        self.assertNotIn("oceanbase-/-seekdb", anchors)

    def test_tab_titles_keep_the_old_stripping(self):
        self.assertIn("macos-linux", anchors_of('<Tabs>\n<Tab title="macOS / Linux">\nx\n</Tab>\n</Tabs>\n'))

    def test_explicit_id_wins(self):
        self.assertEqual(anchors_of('<Tab title="New Agent" id="new-agent">\nx\n</Tab>\n'), {"new-agent"})


class HeadingLinkTest(unittest.TestCase):
    def test_link_in_heading_contributes_its_text(self):
        self.assertEqual(
            check_links.slugify("1. [Register/Login](https://app.arize.com/auth/join) to Arize"),
            "1-register/login-to-arize",
        )


class InternalLinkTest(unittest.TestCase):
    def test_directory_link_resolves_to_index_for_anchor_checks(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            for ext in (".mdx", ".md"):
                folder = root / ext[1:]
                folder.mkdir()
                index = folder / ("index" + ext)
                index.write_text("## Setup", encoding="utf-8")
                url = f"./{folder.name}/#missing"
                target = check_links.resolve_internal_link(url, root / "page.mdx")
                self.assertEqual(target, index)
                self.assertFalse(check_links.anchor_check_skipped(url, target))

    def test_missing_anchor_is_still_reported(self):
        with tempfile.TemporaryDirectory() as d:
            page = Path(d) / "page.mdx"
            page.write_text("## Real Heading\n\nSee [x](#real-heading) and [y](#no-such-heading).\n", encoding="utf-8")
            anchors = check_links.extract_anchors(page)
            targets = [url[1:] for _, _, url in check_links.extract_links(page) if url.startswith("#")]
            self.assertEqual([t for t in targets if t not in anchors], ["no-such-heading"])


class PlaceholderUrlTest(unittest.TestCase):
    def test_placeholder_tokens_are_skipped(self):
        self.assertIsNotNone(check_links.PLACEHOLDER_RE.search("https://udify.app/chatbot/YOUR_APP_TOKEN"))
        self.assertIsNotNone(check_links.PLACEHOLDER_RE.search("https://example.com/v1?key=YOUR_API_KEY"))

    def test_slugs_containing_your_are_still_checked(self):
        self.assertIsNone(check_links.PLACEHOLDER_RE.search(
            "https://developers.cloudflare.com/fundamentals/security/protect-your-origin-server/"))


def external_media_of(content: str) -> list[tuple[int, str]]:
    with tempfile.TemporaryDirectory() as d:
        page = Path(d) / "page.mdx"
        page.write_text(content, encoding="utf-8")
        return check_links.find_external_media(page)


class ExternalMediaTest(unittest.TestCase):
    def test_markdown_image_from_url_is_reported(self):
        content = "Intro.\n\n<Frame>\n  ![Node Panel](https://cdn.example.com/a.png)\n</Frame>\n"
        self.assertEqual(external_media_of(content), [(4, "https://cdn.example.com/a.png")])

    def test_media_tags_are_reported_across_lines(self):
        content = '<video controls src="https://cdn.example.com/v.mp4" />\n<img\n  alt="Form"\n  src="https://cdn.example.com/f.png"\n/>\n'
        self.assertEqual(external_media_of(content), [(1, "https://cdn.example.com/v.mp4"), (2, "https://cdn.example.com/f.png")])

    def test_repo_paths_and_plain_links_pass(self):
        content = "![Node Panel](/images/use-dify/workflow/a.png)\n\nSee [the diagram](https://example.com/d.png).\n"
        self.assertEqual(external_media_of(content), [])

    def test_code_is_exempt(self):
        content = "Use `![alt](https://x.com/a.png)` in Markdown.\n\n```markdown\n![alt](https://x.com/b.png)\n```\n\n![Real](https://x.com/c.png)\n"
        self.assertEqual(external_media_of(content), [(7, "https://x.com/c.png")])

    def test_longer_and_tilde_fences_are_exempt(self):
        content = (
            "````mdx\n```markdown\n![a](https://x.com/a.png)\n```\n![b](https://x.com/b.png)\n````\n"
            "~~~\n<img src=\"https://x.com/c.png\" />\n~~~\n"
            "Use `` ![d](https://x.com/d.png) `` inline.\n"
            "![Real](https://x.com/e.png)\n"
        )
        self.assertEqual(external_media_of(content), [(11, "https://x.com/e.png")])

    def test_image_props_and_jsx_values_are_reported(self):
        content = (
            '<Card title="Guide" img="https://x.com/card.png" href="/en/a" />\n'
            '<video poster="https://x.com/p.png" src="/images/v.mp4" />\n'
            '<img src={"https://x.com/j.png"} />\n'
            "![Upper](HTTPS://x.com/u.png)\n"
            '<iframe src="https://www.youtube.com/embed/x" />\n'
        )
        self.assertEqual(external_media_of(content), [
            (1, "https://x.com/card.png"), (2, "https://x.com/p.png"),
            (3, "https://x.com/j.png"), (4, "HTTPS://x.com/u.png"),
        ])


class ProductNavigationTest(unittest.TestCase):
    def test_product_pages_and_menu_groups(self):
        tabs = [
            {"tab": "Use", "pages": ["missing-page"]},
            {"tab": "Develop", "menu": [
                {"item": "SDK", "pages": ["missing-sdk"]},
                {"item": "API", "groups": [
                    {"group": "Guides", "root": "missing-root", "pages": ["missing-guide"]},
                    {"group": "Generated", "openapi": "api.yaml", "pages": ["GET /apps"]},
                ]},
            ]},
        ]
        lang = {"language": "en", "products": [{"product": "Cloud", "tabs": tabs}]}
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "docs.json"
            path.write_text(json.dumps({"navigation": {"languages": [lang]}}), encoding="utf-8")
            with patch.object(check_links, "DOCS_JSON", path), patch.object(check_links, "REPO_ROOT", Path(d)):
                issues = check_links.check_docs_json()
        self.assertEqual(len(issues), 4)
        for page in ("missing-page", "missing-sdk", "missing-root", "missing-guide"):
            self.assertTrue(any(page in msg for _, msg in issues))


class DocsJsonAssetTest(unittest.TestCase):
    def test_logo_and_favicon_urls_are_reported(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "docs.json"
            path.write_text(json.dumps({
                "favicon": {"light": "/logo/f.png", "dark": "https://x.com/f.png"},
                "logo": {"light": "https://x.com/l.svg", "dark": "/logo/d.svg", "href": "https://docs.dify.ai"},
            }), encoding="utf-8")
            original = check_links.DOCS_JSON
            check_links.DOCS_JSON = path
            try:
                issues = [msg for _, msg in check_links.check_docs_json()]
            finally:
                check_links.DOCS_JSON = original
        self.assertEqual(len(issues), 2)
        self.assertTrue(issues[0].startswith("favicon.dark "))
        self.assertTrue(issues[1].startswith("logo.light "))


if __name__ == "__main__":
    unittest.main()
