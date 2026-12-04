# Make the consultation skill useful in your app

The connector supplies access. The skill supplies judgment about **when and how**
to use it. Neither installs the other. Start with a proven connection, then add
one instruction-only skill—not a memory-sync service or another MCP server.

## Choose one

- General shared agent: [consult-openclaw](../skills/consult-openclaw/SKILL.md).
- Company example: [consult-clawdia](../examples/consult-clawdia/SKILL.md).
  This is a **draft for operator customization**, not a deployed company policy.

Use one variant per target; don't install both with overlapping triggers for the
same agent. These are portable instructions, not a universal installer. A skill
loaded in one app does not automatically appear in other apps or remote workers.

## Customize four things

Edit the Target profile and description before company distribution:

| Field | Put in it | Leave out |
|---|---|---|
| Target | Exact connector label and operator-verified company Gateway/agent | Personal pilot identity, guessed IDs, authentication secrets |
| Useful scope | 3–6 categories this agent actually knows or can retrieve | Invented integrations, “ask it everything” |
| Sharing | Approved app accounts, data classes, audience and exclusions | Credentials, customer examples, claims of private conversation isolation |
| Actions | Existing standing authority, required approvals, operator support route | Blanket permission from having a read/write grant |

For Clawdia, edit `examples/clawdia-profile.json`, then run
`python3 scripts/build.py`. The generated work skill uses the exact common
workflow from the generic skill. Do not separately maintain two async/safety
algorithms. For another organization, adapt the generic profile or fork this
small example generator; keep one canonical maintained copy for your deployment.

A profile with no approved sharing boundary is usable for synthetic/public tests,
not silently for real company records. An operator should verify the actual
Gateway and agent; the name “Clawdia” alone does not route or authorize anything.

## Add to each app

### Codex

Copy the chosen **folder** into your repository's `.agents/skills/` or user
`~/.agents/skills/`; preserve existing skills. Verify it appears in skills and
invoke it by name once. Use the actual desktop/CLI user profile, not an unrelated
agent-managed home. Avoid duplicate copies with the same name at several scopes.
Official [discovery and distribution](https://learn.chatgpt.com/docs/build-skills).

### Claude Desktop

ZIP the chosen skill folder, keeping `<skill-name>/SKILL.md` inside the ZIP—not
`SKILL.md` alone at archive root. Upload through its custom Skills surface and
enable it under **Customize → Skills** (or Plugins in versions showing that).
Check organization controls and actual feature availability.
[Official packaging/testing](https://claude.com/docs/skills/how-to).
Installing in Claude Code's filesystem is not proof that Desktop loaded it.

Example from this repository root, with a private distribution output directory:

```sh
mkdir -p .private/dist
(cd examples && zip -r ../.private/dist/consult-clawdia.zip consult-clawdia)
```

### Grok Bot

Give the Bot the chosen instruction body and ask:
“Save this as a private skill named consult-clawdia. Preserve its routing,
permissions, asynchronous retrieval and evidence rules. Do not create a routine.”
Review the saved skill against the source for semantic drift. Use it by name.
If not found, **Connect apps → connected count → Private skills** enables it for
that Bot. Private skills are shared across your Bots; team publication is a
separate explicit action with admin controls.
[Official workflow](https://docs.grok.com/grok-bot/skills-routines-and-automations).

### Cursor

On versions with Agent Skills, use the supported Skills UI or skill folder.
Current docs describe `.agents/skills/` and `.cursor/skills/` project discovery,
and user `~/.agents/skills/` / `~/.cursor/skills/`. The [Cursor skill page](https://cursor.com/docs/context/skills)
currently redirects to Grok Build; confirm your installed Cursor version's
supported route rather than treating that redirect as an app migration.
Verify the skill is listed/loaded and invoke it explicitly. If this version lacks
that route, use its project instructions/rules as the manual fallback below.
Do not assume a local skill or credential is automatically available to cloud agents.

### ChatGPT web

A remote MCP connector does **not** install a local `SKILL.md`. Official guidance
distinguishes standalone skills in desktop/Codex from plugin-distributed skills
available in web Chat/Work. This kit does not publish an app-store plugin.
Use the chosen skill's Markdown body in the applicable project/task instructions
available on your account, then explicitly select the connector and request a
consultation. Treat this as a **manual instruction fallback**, not proven
standalone-skill discovery or persistent cross-chat installation.
A dedicated plugin wrapper can be a later distribution improvement, not a
prerequisite for using the already-working connection.
[OpenAI guidance](https://learn.chatgpt.com/docs/build-skills).

### Manual fallback for any host

Paste the chosen skill's body (below the YAML frontmatter) into that host's
supported project/task instructions. Preserve existing instructions; don't
replace the whole settings field. Include it in the current task if persistent
instructions aren't available. Verify loading and behavior instead of assuming.
This does not change OAuth, tool permission prompts, account policy or authority.

## Optimize from actual work, not an ever-growing prompt

1. Start with 3–6 useful scope categories and one successful company lookup.
2. Try the [synthetic scenarios](../tests/scenarios.json) in a disposable chat with
   stubbed outcomes; then verify a few real, harmless cases per host.
3. Record only useful metrics privately: unnecessary consults, missed context,
   time to useful answer, duplicate sends, and missing source/approval evidence.
4. If it consults too often, narrow the **description and Useful scope**. If it
   misses company knowledge, add two concrete trigger examples from real work,
   stripped of private details. Don't fix routing by saying “always consult.”
5. If slow, batch related questions and ask for concise sources/results. Use a
   focused follow-up only for a material gap. Don't mirror all memory into context.
6. Preserve the send-once/same-run retrieval, target, data and authority rules.
   Changes to them need fresh scenario checks, not merely nicer prose.
7. Test a new chat after updating; confirm this host actually loaded this version.
   Keep an owner/version and remove obsolete copies rather than accumulating rules.

Synthetic walkthroughs are not proof of automatic activation in five real apps.
The published files are drafts to install and qualify, not live installed skills.
