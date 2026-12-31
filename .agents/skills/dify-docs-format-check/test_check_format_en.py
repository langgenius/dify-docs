"""Regression tests for Li-envvar-no-reference in check-format-en.py."""

import runpy
import tempfile
import unittest
from pathlib import Path


CHECKER = runpy.run_path(str(Path(__file__).with_name('check-format-en.py')))
check_frontmatter = CHECKER['check_frontmatter']
check_env = CHECKER['check_env_var_references']
check_images = CHECKER['check_images']
check_links = CHECKER['check_links']
lint_file = CHECKER['lint_file']

REFERENCE = """\
---
title: Environment Variables
---

### Uploads {#uploads}

| Variable | Default | Description |
|:--|:--|:--|
| `UPLOAD_FILE_SIZE_LIMIT` | `15` | Max document size in MB. |
| `TRIGGER_URL` | `http://localhost` | Base prefix for trigger URLs. |
| `OPS_AGENT_TRACE_ENABLED` | `false` | Agent trace export. |

### EXTERNAL_AGENTS_LOGICAL_BUDGET_SECONDS

Seconds a run's external agents may work.
"""

LINK = '/en/self-host/deploy/configuration/environments#uploads'
SEE = f'See [Environment Variables]({LINK}) for details.'


class EnvVarReferenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / 'docs.json').write_text('{}')
        ref = self.root / 'en/self-host/deploy/configuration/environments.mdx'
        ref.parent.mkdir(parents=True)
        ref.write_text(REFERENCE)
        CHECKER['_env_names_cache'].clear()

    def tearDown(self):
        self.tmp.cleanup()

    def flags(self, text, rel='en/self-host/use-dify/page.mdx'):
        page = self.root / rel
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(text)
        return [v.line for v in check_env(page, text.split('\n'))]

    # --- what counts as a variable and a link ---

    def test_paragraph_without_link_is_flagged(self):
        self.assertEqual(self.flags(
            'Intro.\n\nDocuments are capped at 15 MB, adjustable with '
            '`UPLOAD_FILE_SIZE_LIMIT`.\n'), [3])

    def test_paragraph_with_see_link_passes(self):
        self.assertEqual(self.flags(
            f'Capped at 15 MB, adjustable with `UPLOAD_FILE_SIZE_LIMIT`. {SEE}\n'
        ), [])

    def test_absolute_url_counts_as_link(self):
        self.assertEqual(self.flags(
            'Set `TRIGGER_URL`. See [Environment Variables](https://docs.dify.ai'
            '/en/self-host/deploy/configuration/environments#uploads).\n'), [])

    def test_link_to_another_page_does_not_count(self):
        self.assertEqual(self.flags(
            'Set `TRIGGER_URL`. See [Triggers](/en/self-host/use-dify/x).\n'),
            [1])

    def test_assignment_form_is_detected(self):
        self.assertEqual(self.flags('Enable `OPS_AGENT_TRACE_ENABLED=true`.\n'),
                         [1])

    def test_heading_variable_is_learned(self):
        self.assertEqual(self.flags(
            'Raise `EXTERNAL_AGENTS_LOGICAL_BUDGET_SECONDS`.\n'), [1])

    def test_names_outside_the_reference_are_ignored(self):
        self.assertEqual(self.flags(
            'Set `AGENT_TOKEN` and wait for `TASK_STATE_WORKING`.\n'), [])

    def test_out_of_scope_page_is_ignored(self):
        self.assertEqual(self.flags(
            'Set `TRIGGER_URL`.\n', rel='en/cloud/use-dify/page.mdx'), [])

    def test_missing_reference_does_nothing(self):
        (self.root / 'en/self-host/deploy/configuration/environments.mdx'
         ).unlink()
        self.assertEqual(self.flags('Set `TRIGGER_URL`.\n'), [])

    # --- what a unit is ---

    def test_lead_in_list_and_see_paragraph_form_one_unit(self):
        self.assertEqual(self.flags(
            'Adjust these:\n\n- `UPLOAD_FILE_SIZE_LIMIT` (15 MB)\n'
            f'- `TRIGGER_URL`\n\n{SEE}\n'), [])

    def test_list_without_reference_is_flagged_once(self):
        self.assertEqual(self.flags(
            'Adjust these:\n\n- `UPLOAD_FILE_SIZE_LIMIT`\n- `TRIGGER_URL`\n'),
            [3])

    def test_section_closing_see_line_does_not_cover_a_list(self):
        self.assertEqual(self.flags(
            '- `TRIGGER_URL` is public.\n\nAnother paragraph.\n\n'
            f'{SEE}\n'), [1])

    def test_table_with_linked_lead_in_passes(self):
        self.assertEqual(self.flags(
            f'Each limit is adjustable with [environment variables]({LINK}):\n'
            '\n| Type | Variable |\n|:--|:--|\n'
            '| Documents | `UPLOAD_FILE_SIZE_LIMIT` |\n'), [])

    def test_callouts_one_line_attributes_and_unclosed(self):
        self.assertEqual(self.flags(f'<Info>Set `TRIGGER_URL`. {SEE}</Info>\n'),
                         [])
        self.assertEqual(self.flags(
            f'<Note title="Setup">\n  Set `TRIGGER_URL`.\n\n  {SEE}\n</Note>\n'),
            [])
        self.assertEqual(self.flags(
            '<Warning>\nSet `TRIGGER_URL`.\n\nAnother paragraph.\n\n'
            f'{SEE}\n'), [2])

    def test_sibling_accordions_are_separate_units(self):
        self.assertEqual(self.flags(
            '<AccordionGroup>\n  <Accordion title="A">\n'
            '    Raise `UPLOAD_FILE_SIZE_LIMIT`.\n  </Accordion>\n'
            '  <Accordion title="B">\n'
            f'    Set `TRIGGER_URL`. {SEE}\n  </Accordion>\n'
            '</AccordionGroup>\n'), [3])

    def test_sibling_tabs_are_separate_units(self):
        self.assertEqual(self.flags(
            '<Tabs>\n  <Tab title="A">\n  - `UPLOAD_FILE_SIZE_LIMIT`\n'
            f'  </Tab>\n  <Tab title="B">\n  - `TRIGGER_URL` {SEE}\n'
            '  </Tab>\n</Tabs>\n'), [3])

    def test_callout_under_a_bullet_stays_in_the_list(self):
        self.assertEqual(self.flags(
            'Adjust these:\n\n- `UPLOAD_FILE_SIZE_LIMIT`\n\n'
            '  <Info>\n  Applies to documents.\n  </Info>\n\n'
            f'- `TRIGGER_URL`\n\n{SEE}\n'), [])

    def test_frontmatter_headings_and_comments_are_not_scanned(self):
        self.assertEqual(self.flags(
            '---\ndescription: Set `TRIGGER_URL`\n---\n\n'
            '## Configure `TRIGGER_URL`\n\n{/* `TRIGGER_URL` */}\n'), [])

    def test_fenced_code_is_not_scanned_and_does_not_open_callouts(self):
        self.assertEqual(self.flags(
            'Example:\n\n```mdx\n<Note>\nSet `TRIGGER_URL`.\n'
            f'{SEE}\n```\n\nRaise `UPLOAD_FILE_SIZE_LIMIT`.\n'), [9])

    def test_crlf_page_through_lint_file(self):
        page = self.root / 'en/self-host/use-dify/crlf.mdx'
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_bytes(b'Intro.\r\n\r\nSet `TRIGGER_URL`.\r\n')
        lines = [v.line for v in lint_file(page)['env_vars']]
        self.assertEqual(lines, [3])


class PageSubjectTests(unittest.TestCase):
    """Li-page-subject: a linked page as the subject of a sentence."""

    def flags(self, text):
        return [v.line for v in check_links(text.split('\n'))
                if v.rule == 'Li-page-subject']

    def test_linked_page_with_the_is_flagged(self):
        self.assertEqual(self.flags(
            'The [Command Index](/en/cli/reference/command-index) lists them.'),
            [1])

    def test_linked_page_after_a_sentence_is_flagged(self):
        self.assertEqual(self.flags(
            'Runs can fail. [Run Apps](/en/cli/run-apps) explains why.'), [1])

    def test_page_noun_after_the_link_is_flagged(self):
        self.assertEqual(self.flags(
            'The [Manage Members](/en/x) guide describes roles.'), [1])

    def test_list_item_and_table_cell_are_flagged(self):
        self.assertEqual(self.flags(
            '- [Run Apps](/en/x) covers modes.\n'
            '| A | [Errors](/en/y) lists codes. |'), [1, 2])

    def test_reader_as_subject_passes(self):
        self.assertEqual(self.flags(
            'See the [Command Index](/en/x) for each command\'s requirements.'),
            [])

    def test_link_mid_sentence_passes(self):
        self.assertEqual(self.flags(
            'Turn it on in [Settings](/en/x) shows nothing new.'), [])

    def test_inline_and_fenced_code_pass(self):
        self.assertEqual(self.flags(
            'Write `[X](/en/x) lists` literally.\n\n```mdx\n'
            'The [X](/en/x) lists them.\n```\n'), [])


class ImageTagTests(unittest.TestCase):
    def test_framed_img_with_width_is_allowed(self):
        lines = [
            '<Frame caption="Condition in the IF/ELSE Node">',
            '  <img src="/images/use-dify/workflow/node-panel.png" alt="Condition in the IF/ELSE Node" width="400" />',
            '</Frame>',
        ]
        self.assertEqual(check_images(lines), [])

    def test_single_line_framed_img_with_jsx_width_is_allowed(self):
        lines = [
            '<Frame caption="Panel"><img src="/images/use-dify/workflow/node-panel.png" alt="Panel" width={400} /></Frame>',
        ]
        self.assertEqual(check_images(lines), [])

    def test_bare_img_and_unsized_framed_img_are_flagged(self):
        lines = [
            '<img src="/images/use-dify/workflow/a.png" alt="A" width="400" />',
            '<Frame caption="B">',
            '  <img src="/images/use-dify/workflow/b.png" alt="B" />',
            '</Frame>',
        ]
        violations = check_images(lines)
        self.assertEqual([(v.line, v.rule) for v in violations], [
            (1, 'I-raw-img-tag'),
            (3, 'I-raw-img-tag'),
        ])

    def test_framed_img_still_checks_caption_alt_and_filename(self):
        lines = [
            '<Frame caption="Expected Caption">',
            '  <img src="/images/use-dify/workflow/Bad_Name.PNG" alt="Different Alt" width="400" />',
            '</Frame>',
        ]
        rules = [v.rule for v in check_images(lines)]
        self.assertEqual(rules, [
            'I-caption-alt-mismatch',
            'I-filename-uppercase-ext',
            'I-filename-non-kebab',
        ])

    def test_img_in_fenced_code_block_is_ignored(self):
        lines = [
            '```mdx',
            '<img src="/images/use-dify/workflow/a.png" alt="A" />',
            '```',
        ]
        self.assertEqual(check_images(lines), [])


class FrontmatterTests(unittest.TestCase):
    def rules(self, text):
        return [v.rule for v in check_frontmatter(text, text.split('\n'))]

    def test_title_and_description_pass(self):
        text = '---\ntitle: Sample\ndescription: Summary of this page\n---\n\nBody.\n'
        self.assertEqual(self.rules(text), [])

    def test_missing_description_is_flagged(self):
        text = '---\ntitle: Sample\n---\n\nBody.\n'
        self.assertEqual(self.rules(text), ['F-desc-missing'])

    def test_empty_description_is_flagged(self):
        for desc_line in ('description:', 'description:   ', 'description: ""'):
            with self.subTest(desc_line=desc_line):
                text = f'---\ntitle: Sample\n{desc_line}\n---\n\nBody.\n'
                self.assertIn('F-desc-missing', self.rules(text))


if __name__ == '__main__':
    unittest.main()
