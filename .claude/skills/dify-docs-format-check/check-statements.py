#!/usr/bin/env python3
"""Statements checker for Dify docs: "Who can do this?" blocks, old-form
permission statements, starting-point terms, and first steps.

The rules come from writing-guides/style-guide.md § Permission Requirements and
§ Patterns to Use, Location-first instructions. Block errors fail the run; old forms, terms, and
first steps are warnings to report, not to fix unasked.

Usage:
    python3 check-statements.py [--summary] <file> [<file> ...]

Pages are mapped to a product line from their path: <lang>/cloud/ (Dify Cloud),
<lang>/self-host/ (Community Edition), <lang>/cli/, <lang>/api-reference/guides/,
<lang>/develop-plugin/, <lang>/learn/, and top-level pages (shared by both), and
the Enterprise repo's <lang>/<X.Y.x>/ version folders. Enterprise folders older
than EE_BLOCK_FROM keep their current form and are skipped, as are paths outside
these trees.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path


ICON = 'user-lock'
EE_BLOCK_FROM = (3, 13)
SKIPPED_LINES = ('ee-frozen', 'other')

# Block label prefix per language (used in <Accordion title="..."> and <Callout className="who-can who-can-static">).
LABELS = {
    'en': 'Who can do this: ',
    'zh': '可操作角色：',
    'ja': '実行可能：',
}

# Approved parenthetical suffixes in a collapsible <Accordion className="who-can"> title.
TITLE_SUFFIXES = {
    'en': (' (or members with permission)', ' (conditions apply)'),
    'zh': ('（或拥有对应权限的成员）', '（含附加条件）'),
    'ja': ('（または該当権限を持つメンバー）', '（条件あり）'),
}

# The phrase that adds everyone else who holds the permission (custom-role lines only).
ANYONE_ELSE = {
    'en': 'anyone else needs',
    'zh': '其他成员需要',
    'ja': 'その他のメンバーには',
}

# Owner-only role text allowed in a static who-can bar on custom-role lines (no RBAC permission exists).
OWNER_ONLY = {
    'en': 'Owner only',
    'zh': '仅所有者',
    'ja': 'オーナーのみ',
}

# Role names per language and line family. Generic member words (member, 成员,
# メンバー used alone) stay out, so "members can …" is never an old form.
ROLE_WORDS = {
    'en': {'fixed': ['Owner', 'Admin', 'Admins', 'Administrator', 'Administrators', 'Editor', 'Editors'],
           'ee': ['Owner', 'Admin', 'Admins', 'Administrator', 'Administrators', 'Editor', 'Editors']},
    'zh': {'fixed': ['所有者', '管理员', '编辑者', '编辑', '普通成员'],
           'ee': ['所有者', '管理者', '编辑者', '普通成员']},
    'ja': {'fixed': ['オーナー', '管理者', 'エディター'],
           'ee': ['オーナー', '管理者', '編集者']},
}

# Words a block never contains, per language.
BLOCK_FORBIDDEN = {
    'en': ['or above', 'at least', 'custom role'],
    'zh': ['及以上', '或以上', '或更高', '自定义角色'],
    'ja': ['以上のロール', 'カスタムロール'],
}


def _role_alt(lang: str) -> str:
    words = set(ROLE_WORDS[lang]['fixed']) | set(ROLE_WORDS[lang]['ee'])
    return '|'.join(sorted((re.escape(w) for w in words), key=len, reverse=True))


_EN_ROLE = r'(?:owners?|admins?|administrators?|editors?)'
_CODE_OR_BOLD = r'(?:`[^`]+`|\*\*[^*]+\*\*)'
# A zh/ja permission name is a console label in code or bold that contains CJK text;
# names like `ClusterRole` belong to other systems.
_CJK = r'[\u3040-\u30ff\u4e00-\u9fff]'
_CJK_NAME = r'(?:`[^`]*' + _CJK + r'[^`]*`|\*\*[^*]*' + _CJK + r'[^*]*\*\*)'
_ZH_ROLES_NOT_VERB = '所有者|管理员|管理者|编辑者|普通成员'  # 编辑 alone is also a verb

# Old-form statements per language: requirement sentences the block replaces.
# One list per language serves both line families: every pattern describes a form
# no line should keep, so splitting them by family would only miss carried-over text.
OLD_FORMS = {
    'en': [
        re.compile(r'\brequires?\b[^.]{0,80}?\broles?\b', re.I),
        re.compile(r'\b' + _EN_ROLE + r'\b[^.]{0,40}?\bor above\b', re.I),
        re.compile(r'\bat least (?:an? |the )?' + _EN_ROLE + r'\b', re.I),
        re.compile(r'\b(?:hold|holds|have|has) (?:it|them|both|all of them|this permission) by default\b', re.I),
        re.compile(r'\b(?:appears|shows|is shown|is visible) only (?:with|to|for)\b', re.I),
        re.compile(r'\bonly (?:appears|shows) (?:to|for|with)\b', re.I),
        re.compile(r'\bonly (?:the )?(?:workspace )?(?:owners?|admins?|administrators?)\b[^.]{0,80}?\b(?:can|see|sees)\b', re.I),
        re.compile(r'\b(?:the )?(?:workspace )?owners?(?:,| and)\s+(?:admins?|administrators?)\b[^.]{0,60}?'
                   r'\b(?:can|connect|connects|manage|manages|control|controls|see|sees)\b', re.I),
        re.compile(r'\brequires? (?:both |the )?' + _CODE_OR_BOLD + r'[^.]{0,60}?\bpermissions?\b', re.I),
        re.compile(r'\brequires? both \*\*[^*]+\*\* and \*\*[^*]+\*\*', re.I),
        re.compile(r'\bby default, the (?:workspace )?(?:owners?|admins?)\b', re.I),
    ],
    'zh': [
        re.compile(r'(?:' + _role_alt('zh') + r')」?\s*(?:及|或)(?:以上|更高)'),
        re.compile(r'(?:只有|仅限?)(?:工作空间)?(?:' + _ZH_ROLES_NOT_VERB + r')'),
        re.compile(r'工作空间的?所有者(?:和|、)(?:管理员|管理者)'),
        re.compile(r'默认(?:拥有|持有|具有)(?:该|这两项|这些|全部)?权限'),
        re.compile(r'(?:' + _ZH_ROLES_NOT_VERB + r')默认(?:可以?|能够?)'),
        re.compile(r'需要[^。]{0,40}?(?:' + _role_alt('zh') + r')」?\s*角色'),
        re.compile(r'需要[^。]{0,40}?' + _CJK_NAME + r'\s*权限'),
        re.compile(r'需要以下(?:全部)?权限'),
        re.compile(r'仅在拥有[^。]{0,40}?权限时显示'),
    ],
    'ja': [
        re.compile(r'(?<!システム)(?:' + _role_alt('ja') + r')以上'),
        re.compile(r'(?<!システム)(?:' + _role_alt('ja') + r')(?:のみ|だけ)'),  # システム管理者 is the system administrator
        re.compile(r'ワークスペースのオーナー(?:と|、)管理者(?:が|は)'),
        re.compile(r'オーナー(?:と|、)管理者(?:は|が)[^。]{0,80}?できます'),
        re.compile(r'デフォルトでは、(?:' + _role_alt('ja') + r')'),
        re.compile(r'デフォルトで[^。]{0,20}?権限を持'),
        re.compile(r'(?:' + _role_alt('ja') + r')の?ロールが必要'),
        re.compile(_CJK_NAME + r'\s*権限も?が必要'),
        re.compile(r'次の(?:すべての)?権限が必要'),
        re.compile(r'権限(?:を持つ|がある)場合にのみ表示'),
    ],
}

PERMISSION_HEADING = {
    'en': re.compile(r'permission|\brole|\bwho can\b', re.I),
    'zh': re.compile(r'权限|角色|谁可以'),
    'ja': re.compile(r'権限|ロール|できるユーザー'),
}

OPT_OUT = '{/* statements: ignore */}'

_TOGGLE_MESSAGE = '"toggle" as a verb: write "turn on" or "turn off"'
TERMS = [
    (re.compile(r'\bnavigate to\b', re.I), '"navigate to": write "go to"'),
    (re.compile(r'\bpop-?ups?\b', re.I), '"pop-up": write "dialog"'),
    (re.compile(r'(?<![-\w])modals?\b', re.I), '"modal": write "dialog"'),
    (re.compile(r'(?:^|[.!?]\s+|^\s*(?:[-*]|\d+\.)\s+)toggle\b', re.I), _TOGGLE_MESSAGE),
    (re.compile(r'(?<!the )(?<!a )\btoggles?\s+(?:on|off|it|them|the|this|that)\b', re.I), _TOGGLE_MESSAGE),
]

LANGS = ('en', 'zh', 'ja')
SHARED_TREES = ('cli', 'develop-plugin', 'learn')
VERSION_RE = re.compile(r'^(\d+)\.(\d+)\.x$')
FENCE_RE = re.compile(r'^\s*(`{3,}|~{3,})')
HEADING_RE = re.compile(r'^(#{1,6})\s+(.*)$')
INLINE_CODE_RE = re.compile(r'`[^`\n]*`')
LINK_RE = re.compile(r'\[([^\]]*)\]\([^)]*\)')
COMPONENT_OPEN_RE = re.compile(r'^\s*<([A-Z][A-Za-z]*)\b[^>]*?(/?)>')
WHO_CAN_OPEN_RE = re.compile(r'<(Accordion|Callout)\b([^>]*\bclassName="[^"]*\bwho-can\b[^"]*"[^>]*)>')
CLASS_ATTR_RE = re.compile(r'\bclassName="([^"]*)"')
TITLE_ATTR_RE = re.compile(r'\btitle="([^"]*)"')
WHO_CAN_STRAY_RE = re.compile(r'who-can-title|\bclass="[^"]*\bwho-can\b')
TABLE_RE = re.compile(r'^\s*\|')
FIRST_STEP_RE = re.compile(r'^1\.\s+(.*)$')
STEP_OPEN_RE = re.compile(r'^\s*<Step\b')
STEPS_OPEN_RE = re.compile(r'^\s*<Steps\b')


@dataclass
class Finding:
    line: int
    rule: str
    severity: str
    message: str


# ---------- paths ----------

def _parts(path: str) -> list[str]:
    return Path(path).as_posix().split('/')


def lang_for(path: str) -> str | None:
    for part in _parts(path):
        if part in LANGS:
            return part
    return None


def line_for(path: str) -> str:
    parts = _parts(path)
    for i, part in enumerate(parts):
        if part not in LANGS or i + 1 >= len(parts):
            continue
        nxt = parts[i + 1]
        m = VERSION_RE.match(nxt)
        if m:
            return 'ee' if (int(m.group(1)), int(m.group(2))) >= EE_BLOCK_FROM else 'ee-frozen'
        if nxt == 'cloud':
            return 'cloud'
        if nxt == 'self-host':
            return 'ce'
        if nxt in SHARED_TREES:
            return 'shared'
        if nxt == 'api-reference' and i + 2 < len(parts) and parts[i + 2] == 'guides':
            return 'shared'
        if i + 2 == len(parts) and nxt.endswith(('.mdx', '.md')):
            return 'shared'  # top-level pages such as quick-start sit in both navigations
    return 'other'


def _family(line: str) -> str:
    return 'ee' if line == 'ee' else 'fixed'


# ---------- scanning helpers ----------

def _scannable(lines: list[str]) -> list[bool]:
    """True for lines outside frontmatter and fenced code."""
    keep = [True] * len(lines)
    i = 0
    if lines and lines[0].strip() == '---':
        keep[0] = False
        i = 1
        while i < len(lines):
            keep[i] = False
            if lines[i].strip() == '---':
                i += 1
                break
            i += 1
    fence = None
    for j in range(i, len(lines)):
        m = FENCE_RE.match(lines[j])
        if fence is None and m:
            fence = m.group(1)[0]
            keep[j] = False
            continue
        if fence is not None:
            keep[j] = False
            if m and m.group(1)[0] == fence:
                fence = None
    return keep


def _who_can_spans(lines: list[str]) -> list[tuple[int, int, bool, str]]:
    """(start, end, closed, tag) line indexes, inclusive, of each who-can block outside code.
    An unclosed block spans its opening paragraph only, so it hides nothing after it."""
    keep = _scannable(lines)
    spans = []
    i = 0
    while i < len(lines):
        m = WHO_CAN_OPEN_RE.search(lines[i]) if keep[i] else None
        if m:
            tag = m.group(1)
            close_tag = f'</{tag}>'
            j = i
            while j < len(lines) and close_tag not in lines[j]:
                j += 1
            if j < len(lines):
                spans.append((i, j, True, tag))
                i = j + 1
                continue
            end = i
            while end + 1 < len(lines) and lines[end + 1].strip():
                end += 1
            spans.append((i, end, False, tag))
            i = end + 1
        else:
            i += 1
    return spans


def _closing_index(lines: list[str], start: int, name: str) -> int:
    for j in range(start, len(lines)):
        if f'</{name}>' in lines[j]:
            return j
    return start


# ---------- who-can blocks ----------

def _class_tokens(attrs: str) -> set[str]:
    m = CLASS_ATTR_RE.search(attrs)
    return set(m.group(1).split()) if m else set()


def _starts_with_role(text: str, lang: str, family: str) -> bool:
    if lang == 'en':
        return bool(re.match(r'(?:The )?(?:' + _role_alt('en') + r')\b', text))
    return any(text.startswith(w) for w in ROLE_WORDS[lang][family])


def _has_anyone_else(text: str, lang: str) -> bool:
    if lang == 'zh':
        return ANYONE_ELSE['zh'] in text or ('其他' in text and '权限' in text)
    if lang == 'en':
        return ANYONE_ELSE['en'] in text.lower()
    return ANYONE_ELSE[lang] in text


def check_who_can_blocks(path: str, lines: list[str]) -> list[Finding]:
    line = line_for(path)
    lang = lang_for(path)
    if line in SKIPPED_LINES or lang is None:
        return []
    family = _family(line)
    label = LABELS[lang]
    findings: list[Finding] = []
    spans = _who_can_spans(lines)
    covered = set()
    for start, end, closed, tag in spans:
        covered.update(range(start, end + 1))
        if not closed:
            findings.append(Finding(start + 1, 'WC-markup', 'error',
                                    f'who-can block is never closed with </{tag}>.'))
            continue
        block_text = '\n'.join(l.strip() for l in lines[start:end + 1])
        m = WHO_CAN_OPEN_RE.search(block_text)
        attrs = m.group(2)
        classes = _class_tokens(attrs)
        if f'icon="{ICON}"' not in attrs:
            findings.append(Finding(start + 1, 'WC-icon', 'error',
                                    f'who-can block without icon="{ICON}".'))
            continue
        body = block_text[m.end():].split(f'</{tag}>', 1)[0].strip()
        if tag == 'Accordion':
            if family == 'fixed':
                findings.append(Finding(start + 1, 'WC-markup', 'error',
                                        'collapsible <Accordion className="who-can"> belongs only to custom-role lines; '
                                        f'use <Callout icon="{ICON}" className="who-can who-can-static"> on fixed-role lines.'))
                continue
            tm = TITLE_ATTR_RE.search(attrs)
            title = tm.group(1) if tm else ''
            if not title.startswith(label):
                findings.append(Finding(start + 1, 'WC-label', 'error',
                                        f'who-can <Accordion> title must start with "{label}".'))
                continue
            rest = title[len(label):]
            problems = []
            matched_suffix = next((s for s in TITLE_SUFFIXES[lang] if rest.endswith(s)), None)
            if matched_suffix is None:
                allowed = ' or '.join(f'"{s.strip()}"' for s in TITLE_SUFFIXES[lang])
                problems.append(f'title must end with {allowed}')
            else:
                roles_part = rest[:-len(matched_suffix)].strip()
                if not _starts_with_role(roles_part, lang, family):
                    problems.append('title must list the default roles right after the label')
            if not body:
                problems.append('expanded body cannot be empty')
            elif not _has_anyone_else(body, lang):
                problems.append(f'expanded body must use "{ANYONE_ELSE[lang]}"')
            lowered = (title + '\n' + body).lower()
            for word in BLOCK_FORBIDDEN[lang]:
                if word in lowered:
                    problems.append(f'"{word}" never appears in the block')
            if problems:
                findings.append(Finding(start + 1, 'WC-shape', 'error', '; '.join(problems) + '.'))
        else:
            if 'who-can-static' not in classes:
                findings.append(Finding(start + 1, 'WC-markup', 'error',
                                        'expanded <Callout className="who-can"> is retired; use '
                                        f'<Accordion icon="{ICON}" className="who-can" title="..."> on custom-role lines '
                                        f'or <Callout icon="{ICON}" className="who-can who-can-static"> on fixed-role lines.'))
                continue
            if not body.startswith(label):
                findings.append(Finding(start + 1, 'WC-label', 'error',
                                        f'who-can block must start with "{label}".'))
                continue
            roles_part = body[len(label):].strip()
            if family == 'ee' and roles_part != OWNER_ONLY[lang]:
                findings.append(Finding(start + 1, 'WC-markup', 'error',
                                        'static <Callout className="who-can who-can-static"> on custom-role lines '
                                        f'is only for "{OWNER_ONLY[lang]}"; use '
                                        f'<Accordion icon="{ICON}" className="who-can" title="..."> instead.'))
                continue
            problems = []
            if roles_part != OWNER_ONLY[lang] and not _starts_with_role(roles_part, lang, family):
                problems.append('the roles must appear right after the label')
            if _has_anyone_else(roles_part, lang) or (lang == 'en' and 'anyone else' in roles_part.lower()):
                problems.append('fixed-role lines name the roles alone')
            lowered = body.lower()
            for word in BLOCK_FORBIDDEN[lang]:
                if word in lowered:
                    problems.append(f'"{word}" never appears in the block')
            if problems:
                findings.append(Finding(start + 1, 'WC-shape', 'error', '; '.join(problems) + '.'))
    keep = _scannable(lines)
    for i, text in enumerate(lines):
        if keep[i] and WHO_CAN_STRAY_RE.search(text) and i not in covered:
            findings.append(Finding(i + 1, 'WC-markup', 'error',
                                    'stray who-can markup outside a valid block; write the opening tag on one line '
                                    f'with className="who-can" (Accordion) or className="who-can who-can-static" (Callout).'))
    return sorted(findings, key=lambda f: f.line)


# ---------- old forms ----------

def check_old_forms(path: str, lines: list[str]) -> list[Finding]:
    line = line_for(path)
    lang = lang_for(path)
    if line in SKIPPED_LINES or lang is None:
        return []
    keep = _scannable(lines)
    for start, end, _closed, _tag in _who_can_spans(lines):
        for k in range(start, end + 1):
            keep[k] = False
    # Sections whose subject is permissions, down to the next heading of the same or higher level.
    skip_level = None
    for i, text in enumerate(lines):
        if not keep[i]:
            continue
        h = HEADING_RE.match(text)
        if h:
            level = len(h.group(1))
            if skip_level is not None and level <= skip_level:
                skip_level = None
            if skip_level is None and PERMISSION_HEADING[lang].search(h.group(2)):
                skip_level = level
            continue
        if skip_level is not None:
            keep[i] = False
    # Opt-outs: the next non-empty line, or the whole component it opens.
    for i, text in enumerate(lines):
        if text.strip() != OPT_OUT:
            continue
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j >= len(lines):
            continue
        m = COMPONENT_OPEN_RE.match(lines[j])
        last = _closing_index(lines, j, m.group(1)) if (m and not m.group(2)) else j
        for k in range(j, last + 1):
            keep[k] = False
    findings: list[Finding] = []
    for i, text in enumerate(lines):
        if not keep[i] or TABLE_RE.match(text) or HEADING_RE.match(text):
            continue
        for pattern in OLD_FORMS[lang]:
            if pattern.search(text):
                findings.append(Finding(i + 1, 'WC-convert', 'warning',
                                        'permission requirement in an old form; '
                                        'convert it to a who-can block when this page is edited.'))
                break
    return findings


# ---------- terms and first steps (English) ----------

def _english_and_checked(path: str) -> bool:
    return lang_for(path) == 'en' and line_for(path) not in SKIPPED_LINES


def check_terms(path: str, lines: list[str]) -> list[Finding]:
    if not _english_and_checked(path):
        return []
    keep = _scannable(lines)
    findings: list[Finding] = []
    for i, text in enumerate(lines):
        if not keep[i]:
            continue
        prose = INLINE_CODE_RE.sub('', text)
        for pattern, message in TERMS:
            if pattern.search(prose):
                findings.append(Finding(i + 1, 'T-term', 'warning', message))
                break
    return findings


def _first_step_issue(text: str) -> bool:
    prose = INLINE_CODE_RE.sub('', text).strip()
    return bool(re.search(r'\b(?:click|select)\b', prose, re.I)) and not prose.startswith('In ')


def check_first_steps(path: str, lines: list[str]) -> list[Finding]:
    if not _english_and_checked(path):
        return []
    keep = _scannable(lines)
    findings: list[Finding] = []
    message = 'a first step starts from its surface: "In <surface>, click **<item>**."'
    in_steps = False
    seen_first_step = False
    awaiting_step_text = False
    in_step_tag = False
    for i, text in enumerate(lines):
        if not keep[i]:
            continue
        if in_step_tag:
            in_step_tag = '>' not in text
            continue
        if STEPS_OPEN_RE.match(text):
            in_steps, seen_first_step = True, False
            continue
        if text.strip().startswith('</Steps>'):
            in_steps = False
            continue
        if in_steps and STEP_OPEN_RE.match(text):
            awaiting_step_text = not seen_first_step
            seen_first_step = True
            in_step_tag = '>' not in text
            continue
        if awaiting_step_text and text.strip() and not text.strip().startswith('<'):
            awaiting_step_text = False
            if _first_step_issue(text):
                findings.append(Finding(i + 1, 'ST-first-step', 'warning', message))
            continue
        m = FIRST_STEP_RE.match(text)
        if m and _first_step_issue(m.group(1)):
            findings.append(Finding(i + 1, 'ST-first-step', 'warning', message))
    return findings


# ---------- CLI ----------

ALL_CHECKS = (check_who_can_blocks, check_old_forms, check_terms, check_first_steps)
LINE_ORDER = ('ce', 'cloud', 'shared', 'ee')


def lint_file(path: Path) -> list[Finding]:
    lines = path.read_text(encoding='utf-8').split('\n')
    findings: list[Finding] = []
    for check in ALL_CHECKS:
        findings.extend(check(str(path), lines))
    return sorted(findings, key=lambda f: (f.line, f.rule))


def _siblings(path: str) -> list[str]:
    """The same page in the other languages, by swapping the language part of the path."""
    parts = _parts(path)
    for i, part in enumerate(parts):
        if part in LANGS:
            return ['/'.join(parts[:i] + [other] + parts[i + 1:]) for other in LANGS if other != part]
    return []


def main(argv: list[str]) -> int:
    flags = [a for a in argv if a.startswith('--')]
    files = [a for a in argv if not a.startswith('--')]
    unknown = [f for f in flags if f != '--summary']
    if unknown or not files:
        if unknown:
            print(f'unknown option: {" ".join(unknown)}', file=sys.stderr)
        print('usage: check-statements.py [--summary] <file> [<file> ...]', file=sys.stderr)
        return 2
    summary = '--summary' in flags
    errors = warnings = 0
    flagged: dict[str, list[str]] = {}
    checked: set[str] = set()
    statement_pages: set[str] = set()  # pages with permission-statement findings, the only rules all three languages share
    for arg in files:
        p = Path(arg)
        if not p.is_file():
            print(f'skip (not a file): {p}', file=sys.stderr)
            continue
        checked.add(Path(arg).as_posix())
        findings = lint_file(p)
        if not findings:
            continue
        print(f'\n### {p}')
        for f in findings:
            print(f'  {f.line:>5}  [{f.rule}] {f.severity}: {f.message}')
        errors += sum(f.severity == 'error' for f in findings)
        warnings += sum(f.severity == 'warning' for f in findings)
        flagged.setdefault(line_for(arg), []).append(Path(arg).as_posix())
        if any(f.rule.startswith('WC-') for f in findings):
            statement_pages.add(Path(arg).as_posix())
    if summary:
        print('\n## Pages with findings, per product line')
        for line in LINE_ORDER:
            if line in flagged:
                print(f'{line}: {len(flagged[line])} files')
                for name in flagged[line]:
                    print(f'  {name}')
        uneven = [(name, sib) for name in sorted(statement_pages) for sib in _siblings(name)
                  if sib in checked and sib not in statement_pages]
        if uneven:
            print('\n## Flagged in some languages only')
            for name, sib in uneven:
                print(f'  {name}  (no findings in {sib})')
    print(f'\nTotal errors: {errors}, warnings: {warnings}')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
