"""Mechanical lint for Dify OpenAPI specs: examples vs schemas, enum coverage, links, x-codeSamples guard."""

import json
import os
import re
import sys
from collections import defaultdict

DOCS = os.environ["DOCS"]
issues = defaultdict(list)  # file -> [msg]


def slug(s):
    out = s.strip().lower()
    out = re.sub(r"\s+", "-", out)
    return out


def resolve(schema, spec, depth=0):
    if depth > 12 or not isinstance(schema, dict):
        return schema
    if "$ref" in schema:
        node = spec
        for part in schema["$ref"].lstrip("#/").split("/"):
            node = node.get(part, {})
        return resolve(node, spec, depth + 1)
    return schema


CHECKS = {"examples": 0, "links": 0, "wire_messages": 0}

def check_example(example, schema, spec, where, f, path=""):
    if not path:
        CHECKS["examples"] += 1
    schema = resolve(schema, spec)
    if not isinstance(schema, dict):
        return
    for comb in ("oneOf", "anyOf", "allOf"):
        if comb in schema:
            return  # combinators: skip deep validation, too noisy to arbitrate mechanically
    stype = schema.get("type")
    if isinstance(example, dict) and (stype in (None, "object")) and "properties" in schema:
        props = schema["properties"]
        addl = schema.get("additionalProperties", True)
        for k, v in example.items():
            key_path = f"{path}.{k}" if path else k
            if k not in props:
                if addl is False or isinstance(addl, dict) is False and addl is not True:
                    issues[f].append(f"{where}: example key `{key_path}` not in schema properties")
                elif addl is True and not isinstance(schema.get("additionalProperties"), dict):
                    issues[f].append(f"{where}: example key `{key_path}` undeclared in schema")
            else:
                check_example(v, props[k], spec, where, f, path=key_path)
        for r in schema.get("required", []):
            if r not in example:
                location = f" at {path}" if path else ""
                issues[f].append(f"{where}: required key `{r}` missing from example{location}")
    elif isinstance(example, list) and "items" in schema:
        for i, item in enumerate(example[:5]):
            check_example(item, schema["items"], spec, where, f, path=f"{path}[{i}]")
    elif "enum" in schema and example is not None:
        if example not in schema["enum"]:
            location = f" at {path}" if path else ""
            issues[f].append(f"{where}: example value {example!r}{location} not in enum {schema['enum']}")


def iter_examples(media):
    if "example" in media:
        yield "(example)", media["example"]
    for name, ex in media.get("examples", {}).items():
        if isinstance(ex, dict) and "value" in ex:
            yield name, ex["value"]


def collect_enum_usage(node, used, spec, depth=0):
    """Record enum values seen anywhere in examples."""
    if depth > 15:
        return
    if isinstance(node, dict):
        for v in node.values():
            collect_enum_usage(v, used, spec, depth + 1)
    elif isinstance(node, list):
        for v in node:
            collect_enum_usage(v, used, spec, depth + 1)
    elif isinstance(node, (str, int, bool)):
        used.add(node)


def iter_wire_examples(spec):
    """Yield ((path, method, status, example name), message) for examples that carry
    an error `code` and `message`."""
    for path, ops in spec.get("paths", {}).items():
        for method, op in ops.items():
            if not isinstance(op, dict):
                continue
            for status, resp in op.get("responses", {}).items():
                media = resp.get("content", {}).get("application/json", {})
                for name, ex in media.get("examples", {}).items():
                    val = ex.get("value")
                    if isinstance(val, dict) and "code" in val and "message" in val:
                        yield (path, method, status, name), val["message"]


SPEC_FILES = [f"{DOCS}/{lang}/api-reference/openapi_service.json" for lang in ("en", "zh", "ja")]
wire_by_lang: dict = {}
rel_by_lang: dict = {}
missing = [f for f in SPEC_FILES if not os.path.exists(f)]
if missing:
    for f in missing:
        print(f"MISSING FILE: {f.replace(DOCS + '/', '')}")
    sys.exit(1)

for f in SPEC_FILES:
    rel = f.replace(DOCS + "/", "")
    with open(f, encoding="utf-8") as _fh:
        spec = json.load(_fh)
    lang = rel.split("/")[0]

    for _key, _msg in iter_wire_examples(spec):
        wire_by_lang.setdefault(lang, {})[_key] = _msg
        rel_by_lang[lang] = rel
        CHECKS["wire_messages"] += 1

    # Build valid page slugs for this language from the already-loaded spec
    valid_pages = set()
    for s2 in [spec]:
        for p, ms in s2["paths"].items():
            for m, op in ms.items():
                if not isinstance(op, dict) or "summary" not in op:
                    continue
                for t in op.get("tags", ["default"]):
                    valid_pages.add(f"/api-reference/{slug(t)}/{slug(op['summary'])}")
                href = (op.get("x-mint") or {}).get("href")
                if href:
                    valid_pages.add(href.split("#")[0])

    all_example_values = set()
    all_enums = []  # (where, enum values)

    for p, ms in spec["paths"].items():
        for m, op in ms.items():
            if not isinstance(op, dict):
                continue
            where = f"{m.upper()} {p}"

            # request body examples vs schema
            for ctype, media in (op.get("requestBody", {}).get("content", {}) or {}).items():
                schema = media.get("schema", {})
                for name, ex in iter_examples(media):
                    check_example(ex, schema, spec, f"{where} req[{name}]", rel)
                    collect_enum_usage(ex, all_example_values, spec)

            # response examples vs schema
            for code, resp in (op.get("responses", {}) or {}).items():
                for ctype, media in (resp.get("content", {}) or {}).items():
                    schema = media.get("schema", {})
                    for name, ex in iter_examples(media):
                        check_example(ex, schema, spec, f"{where} resp{code}[{name}]", rel)
                        collect_enum_usage(ex, all_example_values, spec)

            # param examples + collect enums
            for prm in op.get("parameters", []) or []:
                sch = resolve(prm.get("schema", {}), spec)
                if isinstance(sch, dict) and "enum" in sch:
                    all_enums.append((f"{where} param `{prm['name']}`", sch["enum"]))

            # x-codeSamples guard: a static sample freezes the playground snippet
            if "x-codeSamples" in op:
                issues[rel].append(f"{where}: x-codeSamples present; remove it and let the playground autogenerate")

            # link targets in descriptions
            desc = op.get("description", "") or ""
            for link in re.findall(r"\]\((/[^)\s]+)\)", desc):
                CHECKS["links"] += 1
                if link.startswith("/api-reference/") or re.match(r"^/(en|zh|ja)/api-reference/", link):
                    base = link.split("#")[0]
                    if base not in valid_pages:
                        # MDX guide pages live under api-reference/ too
                        target = f"{DOCS}{base}"
                        if not (os.path.exists(target + ".mdx") or os.path.exists(target + ".md")):
                            issues[rel].append(f"{where}: broken link target {link}")
                else:
                    if not re.match(r"^/(en|zh|ja)/", link):
                        issues[rel].append(f"{where}: non-API link without language prefix: {link}")
                    else:
                        target = f"{DOCS}{link.split('#')[0]}"
                        if not (os.path.exists(target + ".mdx") or os.path.exists(target + ".md")):
                            issues[rel].append(f"{where}: broken doc link {link}")

    # enum coverage: every enum value in schemas seen in at least one example (warning-level)
    def walk_schemas(node, ctx, depth=0):
        if depth > 15 or not isinstance(node, dict):
            return
        if "enum" in node and isinstance(node["enum"], list):
            missing = [v for v in node["enum"] if v not in all_example_values]
            if missing and len(missing) < len(node["enum"]):  # fully-unused enums too noisy; report partial
                issues[rel].append(f"enum partially unexercised in examples ({ctx}): missing {missing}")
        for k, v in node.items():
            if isinstance(v, dict):
                walk_schemas(v, ctx if len(ctx) > 60 else f"{ctx}.{k}", depth + 1)
            elif isinstance(v, list):
                for it in v:
                    walk_schemas(it, ctx, depth + 1) if isinstance(it, dict) else None

    # keep enum sweep opt-in via env (noisy)
    if os.environ.get("ENUM_SWEEP"):
        walk_schemas(spec.get("components", {}).get("schemas", {}), "components", 0)

# Wire strings — the error `code` and `message` an example shows — are what the server
# returns, so they stay English in every language spec. A translated or invented message
# is a defect the schema lint cannot see, because each side is independently well formed.
_en_wire = wire_by_lang.get("en", {})
for _lang, _msgs in wire_by_lang.items():
    if _lang == "en":
        continue
    for _key, _msg in _msgs.items():
        _want = _en_wire.get(_key)
        if _want is not None and _msg != _want:
            _path, _method, _status, _name = _key
            issues[rel_by_lang[_lang]].append(
                f"wire message differs from en ({_method.upper()} {_path} {_status} "
                f"example '{_name}'): {_msg!r} != {_want!r}"
            )

total = sum(len(v) for v in issues.values())
print(f"checked: {CHECKS}")
print(f"TOTAL ISSUES: {total}\n")
for f in sorted(issues):
    print(f"### {f} ({len(issues[f])})")
    seen = set()
    for msg in issues[f]:
        if msg in seen:
            continue
        seen.add(msg)
        print("  -", msg)
    print()
