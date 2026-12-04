# Repository contract

- This repository owns a public setup guide and instruction-only skill kit.
  It does not install the relay or authorize live Gateway/account changes.
- `skills/consult-openclaw/SKILL.md` owns the shared execution workflow.
  `examples/clawdia-profile.json` owns the example company profile.
  Generate `examples/consult-clawdia/SKILL.md` with `python3 scripts/build.py`;
  never hand-edit that generated file.
- Keep docs/skills at most 220 lines; use focused linked files when needed.
- Preserve evidence labels: documented, observed pilot, user-reported, pending.
  Never convert synthetic or static tests into live app compatibility claims.
- Preserve credentials, grants, pairing codes and raw private receipts outside
  tracked files. `.private/` is local-only; never force-add it or publish a filled
  access register. Public examples use synthetic data and no personal identifiers.
- Validate changes with `python3 scripts/build.py --check`,
  `python3 scripts/check.py`, and `python3 -m unittest discover -s tests -v`.
  The OAuth snippet test parses only; do not execute a live registration to test docs.
- Before publication, inspect the staged diff and run a redacted secret scan.
  Skill/config documentation is not permission to install or modify a live runtime.
