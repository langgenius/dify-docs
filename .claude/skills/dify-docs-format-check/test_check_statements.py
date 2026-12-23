"""Regression tests for check-statements.py: who-can blocks, old-form statements,
terms, and first steps."""

import io
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path


CHECKER = runpy.run_path(str(Path(__file__).with_name('check-statements.py')))
line_for = CHECKER['line_for']
check_who_can_blocks = CHECKER['check_who_can_blocks']
check_old_forms = CHECKER['check_old_forms']
check_terms = CHECKER['check_terms']
check_first_steps = CHECKER['check_first_steps']
main = CHECKER['main']

CE = 'en/self-host/use-dify/a.mdx'
CLOUD = 'en/cloud/use-dify/a.mdx'
SHARED = 'en/cli/a.mdx'
EE = 'en/3.14.x/use/a.mdx'
EE_FROZEN = 'en/3.12.x/use/a.mdx'

STATIC_OPEN = '<Callout icon="user-lock" className="who-can who-can-static">'
STATIC_CLOSE = '</Callout>'
ACC_CLOSE = '</Accordion>'

EE_TITLE = 'Who can do this: Owner, Admins (or members with permission)'
EE_BODY = 'Anyone else needs `Edit and delete credentials`.'


def ee_block(body=EE_BODY, title=EE_TITLE, icon='user-lock', cls='who-can'):
    return [f'<Accordion icon="{icon}" className="{cls}" title="{title}">', body, ACC_CLOSE]


def fixed_block(text='Who can do this: Owner, Admins, and Editors', open_tag=STATIC_OPEN):
    return [open_tag, text, STATIC_CLOSE]


def rules(findings):
    return [(f.rule, f.severity) for f in findings]


class LineForTests(unittest.TestCase):
    def test_trees(self):
        cases = {
            'en/cloud/use-dify/a.mdx': 'cloud',
            'zh/self-host/use-dify/a.mdx': 'ce',
            'ja/cli/build-apps.mdx': 'shared',
            'en/api-reference/guides/knowledge.mdx': 'shared',
            'en/learn/a.mdx': 'shared',
            'en/develop-plugin/a.mdx': 'shared',
            'en/3.14.x/use/monitor/logs.mdx': 'ee',
            '/x/Dify-Enterprise-Docs/zh/3.13.x/use/a.mdx': 'ee',
            'en/3.12.x/use/a.mdx': 'ee-frozen',
            'en/3.10.x/use/a.mdx': 'ee-frozen',
            'writing-guides/style-guide.md': 'other',
        }
        for path, expected in cases.items():
            with self.subTest(path=path):
                self.assertEqual(line_for(path), expected)


class WhoCanTests(unittest.TestCase):
    def test_ee_accordion_passes(self):
        self.assertEqual(check_who_can_blocks(EE, ee_block()), [])

    def test_ee_conditions_apply_suffix_passes(self):
        title = 'Who can do this: Owner, Admins, Editors, creator (conditions apply)'
        body = ("Anyone else needs `View and manage logs and annotations` on the app. "
                "Opening a run's details also needs `Create apps`.")
        self.assertEqual(check_who_can_blocks(EE, ee_block(body=body, title=title)), [])

    def test_ee_two_permission_form_passes(self):
        body = 'Anyone else needs `Create apps` and `Manage tools`.'
        self.assertEqual(check_who_can_blocks(EE, ee_block(body=body)), [])

    def test_ee_list_form_passes(self):
        lines = [
            f'<Accordion icon="user-lock" className="who-can" title="{EE_TITLE}">',
            'Anyone else needs all of these permissions:',
            '', '- `Create apps`', '- `Manage tools`', '- `Edit and delete credentials`',
            ACC_CLOSE,
        ]
        self.assertEqual(check_who_can_blocks(EE, lines), [])

    def test_ee_linked_permission_name_passes(self):
        body = ('Anyone else needs '
                '[`Create apps`](/en/3.14.x/use/workspace/permission-reference#create-apps).')
        self.assertEqual(check_who_can_blocks(EE, ee_block(body=body)), [])

    def test_ee_body_without_anyone_else_fails(self):
        self.assertEqual(rules(check_who_can_blocks(EE, ee_block(body='The Owner and Admins.'))),
                         [('WC-shape', 'error')])

    def test_ee_bad_suffix_fails(self):
        title = 'Who can do this: Owner, Admins · or with required permission'
        self.assertEqual(rules(check_who_can_blocks(EE, ee_block(title=title))),
                         [('WC-shape', 'error')])

    def test_ee_missing_suffix_fails(self):
        title = 'Who can do this: Owner, Admins'
        self.assertEqual(rules(check_who_can_blocks(EE, ee_block(title=title))),
                         [('WC-shape', 'error')])

    def test_ee_static_callout_fails(self):
        self.assertEqual(rules(check_who_can_blocks(EE, fixed_block())),
                         [('WC-markup', 'error')])

    def test_ee_owner_only_static_callout_passes(self):
        self.assertEqual(check_who_can_blocks(EE, fixed_block('Who can do this: Owner only')), [])
        self.assertEqual(check_who_can_blocks('zh/3.13.x/use/a.mdx', fixed_block('可操作角色：仅所有者')), [])
        self.assertEqual(check_who_can_blocks('ja/3.13.x/use/a.mdx', fixed_block('実行可能：オーナーのみ')), [])

    def test_ee_table_body_with_anyone_else_needs_passes(self):
        lines = [
            '<Accordion icon="user-lock" className="who-can" title="Who can do this: Owner, Admins, Editors, creator (or members with permission)">',
            'Anyone else needs `View and manage logs and annotations` on the app.',
            '',
            'Additional permissions by action:',
            '',
            '| Action | Additional permissions |',
            '|:--|:--|',
            '| View Workflow run details | `Create apps` |',
            '</Accordion>',
        ]
        self.assertEqual(check_who_can_blocks(EE, lines), [])

    def test_ce_static_callout_passes(self):
        self.assertEqual(check_who_can_blocks(CE, fixed_block()), [])

    def test_ce_static_callout_with_creator_passes(self):
        text = 'Who can do this: Owner, Admins, and the Editor who created the app'
        self.assertEqual(check_who_can_blocks(CE, fixed_block(text)), [])

    def test_ce_accordion_fails(self):
        self.assertEqual(rules(check_who_can_blocks(CE, ee_block())),
                         [('WC-markup', 'error')])

    def test_cloud_accordion_fails(self):
        self.assertEqual(rules(check_who_can_blocks(CLOUD, ee_block())),
                         [('WC-markup', 'error')])

    def test_ce_static_with_anyone_else_fails(self):
        text = 'Who can do this: Owner and Admins, or anyone else with `X`.'
        self.assertEqual(rules(check_who_can_blocks(CE, fixed_block(text))),
                         [('WC-shape', 'error')])

    def test_retired_expanded_callout_fails(self):
        lines = [
            '<Callout icon="user-lock" className="who-can">',
            '<span className="who-can-title">Who can do this?</span> The Owner and Admins.',
            '</Callout>',
        ]
        self.assertEqual(rules(check_who_can_blocks(CE, lines)), [('WC-markup', 'error')])

    def test_wrong_label_fails(self):
        title = 'Who can use this: Owner, Admins (or members with permission)'
        self.assertEqual(rules(check_who_can_blocks(EE, ee_block(title=title))),
                         [('WC-label', 'error')])

    def test_wrong_icon_fails(self):
        self.assertEqual(rules(check_who_can_blocks(EE, ee_block(icon='lock'))),
                         [('WC-icon', 'error')])

    def test_attribute_order_passes(self):
        lines = [
            f'<Accordion className="who-can" title="{EE_TITLE}" icon="user-lock">',
            EE_BODY,
            ACC_CLOSE,
        ]
        self.assertEqual(check_who_can_blocks(EE, lines), [])

    def test_class_order_on_static_callout_passes(self):
        open_tag = '<Callout className="who-can-static who-can" icon="user-lock">'
        self.assertEqual(check_who_can_blocks(CE, fixed_block(open_tag=open_tag)), [])

    def test_indented_block_inside_step_passes(self):
        lines = ['<Steps>', '  <Step title="Open settings">']
        lines += ['    ' + line for line in ee_block()]
        lines += ['  </Step>', '</Steps>']
        self.assertEqual(check_who_can_blocks(EE, lines), [])

    def test_one_line_block_passes(self):
        line = f'<Accordion icon="user-lock" className="who-can" title="{EE_TITLE}">{EE_BODY}</Accordion>'
        self.assertEqual(check_who_can_blocks(EE, [line]), [])

    def test_or_above_inside_block_fails(self):
        self.assertEqual(rules(check_who_can_blocks(CE, fixed_block('Who can do this: Editor or above'))),
                         [('WC-shape', 'error')])

    def test_custom_role_inside_ee_block_fails(self):
        body = 'Anyone else needs `Create apps` via a custom role.'
        self.assertEqual(rules(check_who_can_blocks(EE, ee_block(body=body))),
                         [('WC-shape', 'error')])

    def test_finding_points_at_the_block_line(self):
        lines = ['Intro.', ''] + ee_block(body='The Owner and Admins.')
        self.assertEqual([f.line for f in check_who_can_blocks(EE, lines)], [3])

    def test_frozen_ee_folder_is_skipped(self):
        self.assertEqual(check_who_can_blocks(EE_FROZEN, ee_block(body='The Owner and Admins.')), [])

    def test_other_tree_is_skipped(self):
        self.assertEqual(check_who_can_blocks('writing-guides/style-guide.md',
                                              ee_block(body='The Owner and Admins.')), [])


class OldFormTests(unittest.TestCase):
    CORPUS = [
        (CLOUD, 'Creating and managing agents requires the Editor role or above.'),
        (CLOUD, 'Editing a workflow together and commenting on it require the Editor role or above.'),
        (CLOUD, 'Exporting logs requires the Owner or Admin role.'),
        (CLOUD, "Configuring an app's tracing requires the Owner or Admin role, or the Editor role on an app you created."),
        (CE, '- Your workspace role is Editor or above.'),
        (SHARED, '- The account the agent signs in with has the Editor role or above.'),
        (SHARED, 'For example, building and changing apps takes the Editor role or above.'),
        (SHARED, 'Only the workspace owner and admins can create, view, and delete keys.'),
        (CLOUD, 'Only the workspace owner, administrators, and editors can modify the knowledge base settings.'),
        (CLOUD, 'Only the workspace owner can delete an archived month.'),
        (CLOUD, 'The workspace Owner and Admins connect external agents and manage them under **External agents**.'),
        (CLOUD, '    - A member\'s agent: the workspace Owner and Admins can delete its connection under **Member connections**.'),
        (EE, 'Remote debugging requires the `Debug plugins` permission.'),
        (EE, 'The workspace Owner and Admins hold it by default.'),
        (EE, 'The Owner, Admins, and Editors hold both by default; other members can hold them through a custom role.'),
        (EE, 'The workspace Owner, Admins, Editors, and the app\'s creator have it by default.'),
        (EE, 'Deploying and undeploying an app require the **Deploy app** permission.'),
        (EE, 'Changing a deployed app\'s access points requires both **View access points** and **Manage access points**.'),
        (EE, 'By default, the Owner, Admin, and Editor roles can create, edit, and publish library skills.'),
        (EE, 'By default, the workspace Owner, Admins, and Editors can configure tracing.'),
        (EE, 'The **Logs** tab appears only with the `View and manage logs and annotations` permission.'),
        (EE, 'The workspace Owner and Admins hold all of them by default.'),
    ]

    def test_corpus_forms_are_reported(self):
        for path, line in self.CORPUS:
            with self.subTest(line=line):
                self.assertEqual(rules(check_old_forms(path, ['Intro.', '', line])),
                                 [('WC-convert', 'warning')])

    def test_two_paragraph_info_reports_both_lines(self):
        lines = ['<Info>',
                 'Creating or deleting knowledge base API keys requires the `Manage knowledge base API keys` permission.',
                 '',
                 'The workspace Owner and Admins hold it by default.',
                 '</Info>']
        self.assertEqual([f.line for f in check_old_forms(EE, lines)], [2, 4])

    def test_negatives_are_not_reported(self):
        # Review Focus 1.
        for line in ('Workspace members can view the list.',
                     'Requires Python 3.11 or above.',
                     'Dify 1.19.0 or above can import it.',
                     'Each member at least sees the app list.'):
            with self.subTest(line=line):
                self.assertEqual(check_old_forms(CE, [line]), [])

    def test_requirements_that_are_not_permissions_are_not_reported(self):
        # False positives found in the Enterprise docs and dify-docs corpora.
        for line in ('Requires the `langgenius/dify-ee-api-insecure` image.',
                     '`LLM` type models also require `completion_params` and `mode` parameters.',
                     'Password resets require `CONSOLE_WEB_URL` to be set.',
                     'Each chunk requires `content`.'):
            with self.subTest(line=line):
                self.assertEqual(check_old_forms(EE, [line]), [])

    ZH_JA_CORPUS = [
        ('zh/cloud/use-dify/a.mdx', '创建和管理 Agent 需要「编辑」及以上角色。'),
        ('zh/cloud/use-dify/a.mdx', '导出日志需要所有者或管理员角色。'),
        ('zh/cloud/use-dify/a.mdx', '导入需要「所有者」或「管理员」角色。'),
        ('zh/cli/a.mdx', '只有工作空间所有者和管理员可以创建、查看和删除密钥。'),
        ('zh/cli/a.mdx', '- Agent 登录所用的账户，角色为编辑者及以上。'),
        ('zh/cloud/use-dify/a.mdx', '配置 Agent 的追踪需要编辑者或更高角色。'),
        ('zh/3.14.x/use/a.mdx', '远程调试需要 `调试插件` 权限。'),
        ('zh/3.14.x/use/a.mdx', '工作空间所有者和管理者默认持有该权限。'),
        ('zh/3.14.x/use/a.mdx', '**日志** 页面仅在拥有 `查看与管理日志与标注` 权限时显示。'),
        ('zh/3.14.x/use/a.mdx', '导入 Agent 则需要同时拥有 **创建 Agent** 和 **导入与导出 Agent** 权限。'),
        ('ja/cloud/use-dify/a.mdx', 'Agent の作成と管理には、エディター以上のロールが必要です。'),
        ('ja/cloud/use-dify/a.mdx', 'ログをエクスポートするには、オーナーまたは管理者のロールが必要です。'),
        ('ja/cloud/use-dify/a.mdx', 'プロバイダーを管理できるのは、ワークスペースのオーナーと管理者のみです。'),
        ('ja/3.14.x/use/a.mdx', 'リモートデバッグには、`プラグインをデバッグ` 権限が必要です。'),
        ('ja/3.14.x/use/a.mdx', 'ワークスペースのオーナーと管理者が、デフォルトでこの権限を持っています。'),
        ('ja/3.14.x/use/a.mdx', '**ログ** ページは、`ログと注釈の表示と管理` 権限を持つ場合にのみ表示されます。'),
        ('ja/3.14.x/use/a.mdx', 'エクスポートとインポートには、次の権限が必要です：'),
    ]

    def test_zh_ja_corpus_forms_are_reported(self):
        for path, line in self.ZH_JA_CORPUS:
            with self.subTest(line=line):
                self.assertEqual(rules(check_old_forms(path, [line])), [('WC-convert', 'warning')])

    def test_zh_ja_negatives_are_not_reported(self):
        # Review Focus 1, plus backlog false positives.
        cases = [
            ('zh/self-host/use-dify/a.mdx', 'Python 3.11 及以上版本'),
            ('zh/self-host/use-dify/a.mdx', '从 Dify 1.19.0 及以上版本导出的应用，只能导入 1.19.0 及以上版本。'),
            ('zh/self-host/use-dify/a.mdx', '点击 **创建令牌**，只给令牌开放任务需要的权限：任何人拿到它，都能做它允许的所有事。'),
            ('zh/develop-plugin/a.mdx', '通常，数据源插件不需要使用 Dify 平台的其他功能，因此不需要额外的权限。'),
            ('zh/self-host/use-dify/a.mdx', '完成设置需要三类 Microsoft 管理权限，往往分别掌握在不同的人手中。'),
            ('zh/3.14.x/deploy/a.mdx', '安装需要集群管理员权限，每个集群执行一次：'),
            ('zh/self-host/use-dify/a.mdx', '仅编辑名称和描述。'),
            ('ja/self-host/use-dify/a.mdx', '3 人以上のメンバーで共有します。'),
            ('ja/self-host/use-dify/a.mdx', '設定には、3 種類の Microsoft 管理者権限が必要です。'),
            ('ja/3.14.x/deploy/a.mdx', '- **権限要件**：`nodes` および `nodes/proxy` を読み取る `ClusterRole` 権限が必要です。'),
        ]
        for path, line in cases:
            with self.subTest(line=line):
                self.assertEqual(check_old_forms(path, [line]), [])

    def test_table_rows_are_skipped(self):
        self.assertEqual(check_old_forms(CE, ['| Logs | the Editor role or above |']), [])

    def test_permission_sections_are_skipped(self):
        lines = ['## Roles and permissions', '', 'Admins hold it by default.',
                 '', '## Export logs', '', 'Exporting logs requires the Owner or Admin role.']
        self.assertEqual([f.line for f in check_old_forms(CE, lines)], [7])

    def test_who_can_sections_are_skipped(self):
        # A section titled by who can act is about permissions: the style guide keeps its body text.
        cases = [
            ('en/3.14.x/use/deploy/overview.mdx', '## Who Can Deploy',
             'Deploying and undeploying an app require the **Deploy app** permission. The workspace '
             'Owner, Admins, Editors, and the app\'s creator have it by default.'),
            ('zh/3.14.x/use/deploy/overview.mdx', '## 谁可以部署',
             '部署和下线应用需要 **部署应用** 权限。工作空间所有者、管理者、编辑者以及应用的创建者默认拥有该权限。'),
            ('ja/3.14.x/use/deploy/overview.mdx', '## デプロイできるユーザー',
             'アプリのデプロイとアンデプロイには **アプリをデプロイ** 権限が必要です。'
             'ワークスペースのオーナー、管理者、編集者、およびアプリの作成者は、デフォルトでこの権限を持ちます。'),
        ]
        for path, heading, body in cases:
            with self.subTest(path=path):
                self.assertNotEqual(check_old_forms(path, ['## Deploy', '', body]), [])
                self.assertEqual(check_old_forms(path, [heading, '', body]), [])

    def test_subsection_inside_permission_section_is_skipped(self):
        lines = ['## Roles', '', '### Owner', '', 'Only the Owner can transfer ownership.']
        self.assertEqual(check_old_forms(CE, lines), [])

    def test_frozen_ee_folder_is_skipped(self):
        # Review Focus 4.
        self.assertEqual(check_old_forms(EE_FROZEN, ['Exporting logs requires the Owner or Admin role.']), [])

    def test_code_and_frontmatter_are_skipped(self):
        lines = ['---', 'description: Only the workspace owner can do this', '---', '',
                 '```', 'requires the Editor role or above', '```']
        self.assertEqual(check_old_forms(CE, lines), [])

    def test_who_can_block_is_skipped(self):
        self.assertEqual(check_old_forms(EE, ee_block()), [])
        self.assertEqual(check_old_forms(CE, fixed_block()), [])

    def test_opt_out_covers_only_the_next_statement(self):
        # Review Focus 5.
        lines = ['{/* statements: ignore */}',
                 'Exporting logs requires the Owner or Admin role.',
                 '',
                 'Creating apps requires the Editor role or above.']
        self.assertEqual([f.line for f in check_old_forms(CE, lines)], [4])

    def test_opt_out_before_component_covers_that_component(self):
        lines = ['{/* statements: ignore */}',
                 '<Info>',
                 'Remote debugging requires the `Debug plugins` permission.',
                 '',
                 'The workspace Owner and Admins hold it by default.',
                 '</Info>',
                 '',
                 'Exporting logs requires the Owner or Admin role.']
        self.assertEqual([f.line for f in check_old_forms(EE, lines)], [8])


class TermTests(unittest.TestCase):
    def test_terms_reported(self):
        for line in ('Navigate to **Settings**.', 'A modal opens.', 'A pop-up appears.',
                     'Toggle **Streaming** on.', '1. Toggle the switch off.'):
            with self.subTest(line=line):
                self.assertEqual(rules(check_terms(CE, [line])), [('T-term', 'warning')])

    def test_terms_not_reported(self):
        for line in ('The toggle is on by default.', 'cross-modal retrieval', 'multimodal models',
                     'Run `navigate to` in the shell.'):
            with self.subTest(line=line):
                self.assertEqual(check_terms(CE, [line]), [])

    def test_terms_skip_non_english_pages(self):
        self.assertEqual(check_terms('zh/self-host/use-dify/a.mdx', ['Navigate to **Settings**.']), [])

    def test_terms_skip_code_blocks(self):
        self.assertEqual(check_terms(CE, ['```', 'A modal opens.', '```']), [])


class FirstStepTests(unittest.TestCase):
    def test_first_step_without_surface_reported(self):
        self.assertEqual(rules(check_first_steps(CE, ['1. Click **Create**.'])),
                         [('ST-first-step', 'warning')])

    def test_compliant_or_non_ui_first_steps_pass(self):
        for line in ('1. In **Studio**, click **Create**.', '1. In your app, click **Logs**.',
                     '1. Run `docker compose up -d`.'):
            with self.subTest(line=line):
                self.assertEqual(check_first_steps(CE, [line]), [])

    def test_nested_list_is_ignored(self):
        lines = ['1. In **Studio**, click **Create**.', '   1. Click **Save**.']
        self.assertEqual(check_first_steps(CE, lines), [])

    def test_later_steps_are_ignored(self):
        lines = ['1. In **Studio**, click **Create**.', '2. Click **Save**.']
        self.assertEqual(check_first_steps(CE, lines), [])

    def test_first_step_component_reported(self):
        lines = ['<Steps>', '  <Step title="Create the app">', '    Click **Create**.', '  </Step>', '</Steps>']
        self.assertEqual([f.line for f in check_first_steps(CE, lines)], [3])


class CliTests(unittest.TestCase):
    def run_main(self, args):
        out = io.StringIO()
        with redirect_stdout(out):
            code = main(args)
        return code, out.getvalue()

    def write(self, root, rel, lines):
        path = Path(root) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('\n'.join(lines) + '\n')
        return str(path)

    def test_warning_only_exits_zero(self):
        with tempfile.TemporaryDirectory() as root:
            ce = self.write(root, 'en/self-host/use-dify/a.mdx', ['Creating apps requires the Editor role or above.'])
            code, out = self.run_main([ce])
        self.assertEqual(code, 0)
        self.assertTrue(out.rstrip().endswith('Total errors: 0, warnings: 1'))

    def test_error_exits_one(self):
        with tempfile.TemporaryDirectory() as root:
            ee = self.write(root, 'en/3.14.x/use/a.mdx', ee_block(body='The Owner and Admins.'))
            code, _ = self.run_main([ee])
        self.assertEqual(code, 1)

    def test_summary_lists_files_per_line(self):
        with tempfile.TemporaryDirectory() as root:
            ce = self.write(root, 'en/self-host/use-dify/a.mdx', ['Creating apps requires the Editor role or above.'])
            ee = self.write(root, 'en/3.14.x/use/a.mdx', ee_block(body='The Owner and Admins.'))
            _, out = self.run_main(['--summary', ce, ee])
        lines = out.splitlines()
        self.assertIn('ce: 1 files', lines)
        self.assertEqual(lines[lines.index('ce: 1 files') + 1].strip(), ce)
        self.assertIn('ee: 1 files', lines)
        self.assertEqual(lines[lines.index('ee: 1 files') + 1].strip(), ee)


class ReviewFixTests(unittest.TestCase):
    """Findings from the code review of 2026-12-18 (live lines in dify-docs and the Enterprise docs)."""

    def test_top_level_pages_are_shared(self):
        self.assertEqual(line_for('en/quick-start.mdx'), 'shared')
        self.assertEqual(line_for('zh/quick-start.mdx'), 'shared')

    def test_terms_and_first_steps_skip_frozen_and_other(self):
        for path in (EE_FROZEN, 'writing-guides/style-guide.md'):
            with self.subTest(path=path):
                self.assertEqual(check_terms(path, ['Navigate to **Settings**.']), [])
                self.assertEqual(check_first_steps(path, ['1. Click **Create**.']), [])

    MISSED = [
        (CE, 'Only workspace owners and admins see **Contacts** in the main navigation, and only they can add, change, or bind people.'),
        (CE, 'The Owner and Admins can add members.'),
        (EE, 'Only Workflow and Chatflow apps can be deployed, and the tab shows only with the **Deploy app** permission.'),
        ('zh/cloud/use-dify/a.mdx', '外部 Agent 由工作空间的所有者和管理员在 **Agents** 页面的 **外部 Agent** 下连接和管理。'),
        ('zh/cloud/use-dify/a.mdx', '    - 其他成员的编码 Agent：工作空间的所有者和管理员可在同一面板的 **成员连接** 下删除它的连接。'),
        ('zh/3.14.x/use/a.mdx', '所有者、管理者和编辑者默认可评测自己有权访问的任何对象。'),
        ('ja/cloud/use-dify/a.mdx', '外部エージェントの接続と管理は、ワークスペースのオーナーと管理者が **Agents** ページの **外部エージェント** で行います。'),
        ('ja/cloud/use-dify/a.mdx', '    - ワークスペース全体：オーナーと管理者は、同じパネルの **ワークスペースのアクセス** で接続の許可をオフにできます。'),
        ('ja/3.14.x/use/a.mdx', 'デフォルトでは、オーナー、管理者、編集者は、アクセスできる対象であればすべて評価できます。'),
        ('ja/3.14.x/use/a.mdx', 'また、このタブは **アプリをデプロイ** 権限がある場合にのみ表示されます。'),
    ]

    def test_previously_missed_forms_are_reported(self):
        for path, line in self.MISSED:
            with self.subTest(line=line):
                self.assertEqual(rules(check_old_forms(path, [line])), [('WC-convert', 'warning')])

    def test_noun_toggle_is_not_reported(self):
        for line in ('Turn the toggle off.', 'Use the toggle on the right.', 'Add a toggle that controls it.'):
            with self.subTest(line=line):
                self.assertEqual(check_terms(CE, [line]), [])

    def test_fenced_comment_is_not_a_heading(self):
        lines = ['## Export', '', '```bash', '# role setup', '```', '',
                 'Exporting logs requires the Owner or Admin role.']
        self.assertEqual([f.line for f in check_old_forms(CE, lines)], [7])

    def test_block_markup_in_code_fence_is_skipped(self):
        lines = ['```mdx'] + ee_block(body='The Owner and Admins.') + ['```']
        self.assertEqual(check_who_can_blocks(EE, lines), [])

    def test_stray_markup_outside_a_detected_block_is_reported(self):
        for open_tag in ('<Accordion icon="user-lock" class="who-can" title="Who can do this: Owner (or members with permission)">',
                         '<Callout icon="user-lock" class="who-can who-can-static">'):
            with self.subTest(open_tag=open_tag):
                lines = [open_tag, EE_BODY, ACC_CLOSE]
                self.assertEqual(rules(check_who_can_blocks(EE, lines)), [('WC-markup', 'error')])

    def test_unclosed_block_is_reported_and_hides_nothing(self):
        lines = [f'<Accordion icon="user-lock" className="who-can" title="{EE_TITLE}">',
                 EE_BODY, '', 'Exporting logs requires the Owner or Admin role.']
        self.assertEqual(rules(check_who_can_blocks(EE, lines)), [('WC-markup', 'error')])
        self.assertEqual([f.line for f in check_old_forms(EE, lines)], [4])

    def test_multiline_step_tag_is_not_step_text(self):
        lines = ['<Steps>', '  <Step', '    title="Select a model"', '  >',
                 '    In **Studio**, click **Create**.', '  </Step>', '</Steps>']
        self.assertEqual(check_first_steps(CE, lines), [])


class CliReviewFixTests(CliTests):
    def test_unknown_flag_is_a_usage_error(self):
        code, _ = self.run_main(['--sumary', 'en/x.mdx'])
        self.assertEqual(code, 2)

    def test_directory_argument_is_skipped(self):
        with tempfile.TemporaryDirectory() as root:
            code, out = self.run_main([root])
        self.assertEqual(code, 0)
        self.assertIn('Total errors: 0, warnings: 0', out)

    def test_summary_lists_pages_flagged_in_some_languages_only(self):
        with tempfile.TemporaryDirectory() as root:
            en = self.write(root, 'en/self-host/use-dify/a.mdx', ['Creating apps requires the Editor role or above.'])
            zh = self.write(root, 'zh/self-host/use-dify/a.mdx', ['创建应用。'])
            _, out = self.run_main(['--summary', en, zh])
        lines = out.splitlines()
        self.assertIn('## Flagged in some languages only', lines)
        after = lines[lines.index('## Flagged in some languages only') + 1:]
        self.assertTrue(any(en in l and zh in l for l in after))


    def test_language_comparison_ignores_english_only_rules(self):
        with tempfile.TemporaryDirectory() as root:
            en = self.write(root, 'en/self-host/use-dify/a.mdx', ['Navigate to **Settings**.'])
            zh = self.write(root, 'zh/self-host/use-dify/a.mdx', ['前往 **设置**。'])
            _, out = self.run_main(['--summary', en, zh])
        self.assertNotIn('## Flagged in some languages only', out)


class JaParityFixTests(unittest.TestCase):
    def test_dake_form_is_reported(self):
        for line in ('キーを作成、表示、削除できるのは、ワークスペースのオーナーと管理者だけです。',
                     '  **チャネル** が表示され、IM を接続または変更できるのは、ワークスペースのオーナーと管理者だけです。'):
            with self.subTest(line=line):
                self.assertEqual(rules(check_old_forms('ja/cli/a.mdx', [line])), [('WC-convert', 'warning')])

    def test_system_administrator_is_not_the_admin_role(self):
        self.assertEqual(check_old_forms('ja/3.14.x/administer/systems/2sv.mdx',
                                         ['1. **システム管理者権限** - システム管理者のみが二段階認証を設定できます。']), [])


class ZhJaBlockTests(unittest.TestCase):
    """Forms approved for tools/translate/formatting-{zh,ja}.md § Who Can Do This? Blocks (2026-12-21)."""

    def test_zh_ee_forms(self):
        cases = [
            ('可操作角色：所有者、管理者（或拥有对应权限的成员）',
             '其他成员需要 `编辑和删除凭据` 权限。', []),
            ('可操作角色：所有者、管理者、编辑者、创建者（含附加条件）',
             '其他成员需要对该应用的 `查看与管理日志与标注` 权限。打开运行详情还需要 `创建应用` 权限。', []),
            ('可操作角色：所有者、管理者（或拥有对应权限的成员）',
             '所有者和管理者。', [('WC-shape', 'error')]),
            ('可操作角色：所有者、管理者 · 或拥有对应权限',
             '其他成员需要 `编辑和删除凭据` 权限。', [('WC-shape', 'error')]),
        ]
        for title, body, expected in cases:
            with self.subTest(title=title, body=body):
                self.assertEqual(rules(check_who_can_blocks('zh/3.14.x/use/a.mdx', ee_block(body=body, title=title))), expected)

    def test_zh_fixed_forms(self):
        cases = [
            ('可操作角色：所有者、管理员、编辑者', []),
            ('可操作角色：所有者、管理员、创建该应用的编辑者', []),
            ('可操作角色：所有者、管理员，其他成员需要 `X` 权限', [('WC-shape', 'error')]),
            ('可操作角色：编辑者及以上角色', [('WC-shape', 'error')]),
        ]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(rules(check_who_can_blocks('zh/self-host/use-dify/a.mdx', fixed_block(text))), expected)

    def test_ja_ee_forms(self):
        cases = [
            ('実行可能：オーナー、管理者（または該当権限を持つメンバー）',
             'その他のメンバーには `認証情報を編集・削除` 権限が必要です。', []),
            ('実行可能：オーナー、管理者、編集者、作成者（条件あり）',
             'その他のメンバーにはアプリに対する `ログと注釈の表示と管理` 権限が必要です。実行の詳細を開くには、`アプリを作成` 権限も必要です。', []),
            ('実行可能：オーナー、管理者（または該当権限を持つメンバー）',
             'オーナーと管理者です。', [('WC-shape', 'error')]),
        ]
        for title, body, expected in cases:
            with self.subTest(title=title, body=body):
                self.assertEqual(rules(check_who_can_blocks('ja/3.14.x/use/a.mdx', ee_block(body=body, title=title))), expected)

    def test_ja_fixed_forms(self):
        cases = [
            ('実行可能：オーナー、管理者、エディター', []),
            ('実行可能：オーナー、管理者、アプリを作成したエディター', []),
            ('実行可能：オーナーと管理者、その他のメンバーには `X` 権限が必要です', [('WC-shape', 'error')]),
        ]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(rules(check_who_can_blocks('ja/self-host/use-dify/a.mdx', fixed_block(text))), expected)

    def test_english_label_on_a_zh_page_fails(self):
        self.assertEqual(rules(check_who_can_blocks('zh/self-host/use-dify/a.mdx',
                                                    fixed_block('Who can do this: 所有者、管理员、编辑者'))),
                         [('WC-label', 'error')])


if __name__ == '__main__':
    unittest.main()
