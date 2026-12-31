"""Regression tests for CJK spacing around literal bold UI labels."""

import runpy
import unittest
from pathlib import Path


CHECKER = runpy.run_path(str(Path(__file__).with_name('check-format-cjk.py')))
check_frontmatter = CHECKER['check_frontmatter']
check_latin_spacing = CHECKER['check_cjk_latin_spacing']
check_bold_spacing = CHECKER['check_cjk_bold_spacing']
check_range_hyphen = CHECKER['check_zh_range_hyphen']
check_ja_sentence_length = CHECKER['check_ja_sentence_length']
check_images = CHECKER['check_images']


class CjkLatinSpacingTests(unittest.TestCase):
    def test_literal_ui_labels_preserve_product_spacing(self):
        for label in ('Skillを表示', 'Agentsを管理', '管理MCP', 'API拡張設定を管理'):
            with self.subTest(label=label):
                self.assertEqual(check_latin_spacing([f'**{label}**']), [])

    def test_prose_before_between_and_after_labels_still_checked(self):
        lines = [
            '使用API，点击 **管理MCP**。',
            '**Skillを表示** とAPI設定と **Agentsを管理**。',
            '**Skillを表示** を選び、APIを設定します。',
        ]
        violations = check_latin_spacing(lines)
        self.assertEqual([(v.line, v.rule) for v in violations], [
            (1, 'CJK-latin-spacing'),
            (2, 'CJK-latin-spacing'),
            (3, 'CJK-latin-spacing'),
        ])

    def test_multiple_labels_with_correct_prose_spacing(self):
        self.assertEqual(check_latin_spacing([
            '**Skillを表示** と **Agentsを管理** を選択します。',
            '点击 **管理MCP** 并使用 API。',
            '[**Skillを表示**](/ja/page) を選びます。',
        ]), [])

    def test_unclosed_bold_does_not_exempt_prose(self):
        for line in ('**Skillを表示', '**Skillを表示*', '*Skillを表示**'):
            with self.subTest(line=line):
                self.assertEqual(len(check_latin_spacing([line])), 1)
        self.assertEqual([v.line for v in check_latin_spacing([
            '**Skillを表示', 'APIを設定**',
        ])], [1, 2])

    def test_odd_bold_markers_do_not_hide_prose(self):
        lines = [
            '- **Dify Marketplaceは現在、**無料**です。',
            '**説明** 使用API**',
            '**説明** **APIを設定** **',
        ]
        self.assertEqual([v.line for v in check_latin_spacing(lines)], [1, 2, 3])

    def test_bold_markers_in_code_and_urls_do_not_affect_balance(self):
        self.assertEqual(check_latin_spacing([
            '`**` と **Skillを表示** を選択します。',
            '[**Skillを表示**](https://example.com/**) を選択します。',
        ]), [])

    def test_masking_does_not_join_surrounding_prose(self):
        self.assertEqual(check_latin_spacing(['日本語**Skillを表示**API']), [])

    def test_bold_code_span_does_not_shift_the_mask(self):
        # Stripping code leaves ****. Paired with the next bold's opening **,
        # it would hide the prose between and expose the bold label instead.
        self.assertEqual([v.line for v in check_latin_spacing([
            '- **`X.`**：在设置API后，再在 **编辑连接** 中填入。',
            '- **`X.`**：在设置 API 后，再在 **编辑Agent** 中填入。',
        ])], [1])

    def test_outer_bold_spacing_still_checked(self):
        line = '点击**管理MCP**按钮'
        self.assertEqual(check_latin_spacing([line]), [])
        self.assertEqual([v.rule for v in check_bold_spacing([line])], [
            'CJK-bold-no-space',
        ])

    def test_other_checks_still_inspect_bold_interiors(self):
        violations = CHECKER['check_cjk_halfwidth_punct'](['**管理MCP:設定**'])
        self.assertEqual([v.rule for v in violations], ['CJK-halfwidth-punct'])

    def test_code_urls_and_nonbold_link_text_keep_existing_behavior(self):
        self.assertEqual(check_latin_spacing([
            '`Skillを表示` と https://example.com/管理MCP',
            '```text',
            'APIを設定 **管理MCP**',
            '```',
            '~~~text',
            '使用API',
            '~~~',
        ]), [])
        violations = check_latin_spacing([
            '[APIを設定](/ja/page)',
            '使用API 和 3种模型',
            '「ライセンスID」を入力します。',
        ])
        self.assertEqual([v.line for v in violations], [1, 2, 3])


class CjkBoldSpacingTests(unittest.TestCase):
    def test_bold_code_span_does_not_pair_with_next_bold(self):
        # The test-failure list in new-agent/external-agents.mdx.
        # Deleting the code left ****, so the closing ** paired with the
        # opening ** of **编辑连接** and 编 was read as an outside neighbor.
        self.assertEqual(check_bold_spacing([
            ('- **`The external service rejected access.`**：令牌缺失、无效，'
             '或无权运行该任务。向维护该 Agent 的人要一个可用的令牌，'
             '再由所有者或管理员在 **编辑连接** 中填入。'),
            '- **`A.`**、**`B.`** 或 **`C.`**：Dify 没能拿到可用的回复。',
            '使用`code`**粗体** 和 **粗体**`code`的写法。',
            '*`code`* 和 **粗体** 中。',
        ]), [])

    def test_bold_code_span_touching_cjk_still_flagged(self):
        self.assertEqual([v.line for v in check_bold_spacing([
            '点击**`Save`** 按钮。',
            '点击 **`Save`**按钮。',
            '- **`A.`**：在**编辑连接** 中填入。',
        ])], [1, 2, 3])


class ZhRangeHyphenTests(unittest.TestCase):
    def test_numeric_ranges_still_flagged(self):
        lines = [
            '最多上传 1-5 个文件。',
            '每批 10–20 条记录。',
            '取值 1 - 5。',
            '第10-20章',
            '取值 0.1-1.0。',
        ]
        violations = check_range_hyphen(lines)
        self.assertEqual([(v.line, v.rule) for v in violations], [
            (1, 'ZH-range-hyphen'),
            (2, 'ZH-range-hyphen'),
            (3, 'ZH-range-hyphen'),
            (4, 'ZH-range-hyphen'),
            (5, 'ZH-range-hyphen'),
        ])

    def test_names_with_digits_not_flagged(self):
        for line in (
            '文件内容的 SHA3-256 哈希值。',
            '使用 SHA33-256 校验。',
            '使用 ISO-8859-1 编码。',
            '使用 Llama-3.1-70B 为例。',
        ):
            with self.subTest(line=line):
                self.assertEqual(check_range_hyphen([line]), [])

    def test_range_after_name_on_same_line_is_reported(self):
        violations = check_range_hyphen(['使用 SHA3-256 哈希，最多 1-5 个。'])
        self.assertEqual(len(violations), 1)
        self.assertIn("'1-5'", violations[0].message)


class JaSentenceLengthTests(unittest.TestCase):
    def test_tags_are_not_measured_as_prose(self):
        for line in (
            '    <img src="/images/administer/authentication/members-auth-email-password-enabled.png" alt="メールアドレス・パスワード認証の設定画面" />',
            '  <a href="/ja/3.14.x/develop/plugins/getting-started/getting-started-dify-plugin" className="text-primary">詳細を見る</a>',
            '<Card title="プラグインの開発" icon="code" href="/ja/3.14.x/develop/plugins/getting-started/cli">',
        ):
            with self.subTest(line=line):
                self.assertEqual(check_ja_sentence_length([line]), [])

    def test_long_text_inside_tags_is_still_measured(self):
        sentence = 'このテキストは' + 'とても長い文章' * 12 + 'です'
        violations = check_ja_sentence_length([f'<p>{sentence}</p>'])
        self.assertEqual([v.rule for v in violations], ['JA-sentence-too-long'])

    def test_br_still_splits_sentences(self):
        half = 'あ' * 50
        self.assertEqual(check_ja_sentence_length([f'{half}<br/>{half}']), [])


class ImageTagTests(unittest.TestCase):
    def test_framed_img_with_width_is_allowed(self):
        lines = [
            '<Frame caption="条件分支的判断条件">',
            '  <img src="/images/use-dify/workflow/node-panel.png" alt="条件分支的判断条件" width="400" />',
            '</Frame>',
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
            '<Frame caption="预期标题">',
            '  <img src="/images/use-dify/workflow/Bad_Name.PNG" alt="不同文本" width="400" />',
            '</Frame>',
        ]
        rules = [v.rule for v in check_images(lines)]
        self.assertEqual(rules, [
            'I-caption-alt-mismatch',
            'I-filename-uppercase-ext',
            'I-filename-non-kebab',
        ])


class FrontmatterTests(unittest.TestCase):
    def rules(self, text):
        return [v.rule for v in check_frontmatter(text, text.split('\n'))]

    def test_title_and_description_pass(self):
        text = '---\ntitle: 示例\ndescription: 页面简介\n---\n\n正文。\n'
        self.assertEqual(self.rules(text), [])

    def test_missing_description_is_flagged(self):
        text = '---\ntitle: 示例\n---\n\n正文。\n'
        self.assertEqual(self.rules(text), ['F-desc-missing'])

    def test_empty_description_is_flagged(self):
        for desc_line in ('description:', 'description:   ', 'description: ""'):
            with self.subTest(desc_line=desc_line):
                text = f'---\ntitle: 示例\n{desc_line}\n---\n\n正文。\n'
                self.assertIn('F-desc-missing', self.rules(text))


if __name__ == '__main__':
    unittest.main()
