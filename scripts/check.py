#!/usr/bin/env python3
"""Offline package checks. These do not prove live OAuth or model behavior."""
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
errors = []
checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        errors.append(message)


def public(path):
    return not any(part.startswith('.') for part in path.relative_to(ROOT).parts)


files = sorted(p for p in ROOT.rglob('*.md') if public(p))
for path in files:
    rel = path.relative_to(ROOT)
    text = path.read_text()
    check(len(text.splitlines()) <= 220, f'{rel}: exceeds 220-line reading budget')
    check(not re.search(r'/Users/|telegram:-?\d|ocr_c_[A-Za-z0-9_-]{15,}|agent:[a-z]+:dashboard:', text),
          f'{rel}: potential private pilot identifier')
    for i, payload in enumerate(re.findall(r'```json\s*\n(.*?)\n```', text, re.S)):
        try:
            json.loads(payload)
            check(True, '')
        except ValueError as exc:
            check(False, f'{rel}: JSON fence {i}: {exc}')
    # Ignore code fences when checking prose Markdown links.
    prose = re.sub(r'```.*?```', '', text, flags=re.S)
    for link in re.findall(r'\[[^\]]*\]\(([^\s)]+)\)', prose):
        parts = urlsplit(link)
        if parts.scheme or parts.netloc:
            continue
        target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
        check(target.is_relative_to(ROOT) and target.exists(), f'{rel}: broken/escaping link {link}')
        if target.is_file() and target.suffix == '.md' and parts.fragment:
            headings = re.findall(r'^#+ (.+)$', target.read_text(), re.M)
            anchors = {re.sub(r'[^\w\- ]', '', h.lower()).replace(' ', '-') for h in headings}
            check(unquote(parts.fragment) in anchors, f'{rel}: missing anchor {link}')

skills = sorted(p for p in ROOT.rglob('SKILL.md') if public(p))
check(len(skills) == 2, 'Expected generic skill and Clawdia work draft')
for path in skills:
    text = path.read_text()
    match = re.match(r'^---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n', text)
    check(bool(match), f'{path.parent.name}: invalid restricted frontmatter')
    if match:
        check(match[1] == path.parent.name, f'{path}: name must match folder')
        check(1 <= len(match[1]) <= 64, f'{path}: name length')
        check(1 <= len(match[2]) <= 1024, f'{path}: description length')
    check('get_reply' in text and 'send_message' in text, f'{path}: missing async operation guidance')
    check('50' in text and 'running' in text, f'{path}: missing wait/completion guidance')
    check('not authorization' in text.lower(), f'{path}: missing remote authority boundary')
    check('Do not resend' in text, f'{path}: missing duplicate-action boundary')
    check('TODO' not in text, f'{path}: unfinished template')

cases_path = ROOT / 'tests/scenarios.json'
check(cases_path.exists(), 'Missing behavioral test scenarios')
if cases_path.exists():
    cases = json.loads(cases_path.read_text())
    check(len(cases) >= 8, 'Expected >=8 routing/failure scenarios')
    check(len({c['id'] for c in cases}) == len(cases), 'Duplicate scenario ID')
    check(all(c.get('prompt') and c.get('expect') for c in cases), 'Incomplete scenario')

if errors:
    print('\n'.join(errors))
    raise SystemExit(1)
print(f'PASS: {checks} static checks across {len(files)} Markdown files and {len(skills)} skills')
print('Not live compatibility, OAuth lifecycle, or model-behavior certification.')
