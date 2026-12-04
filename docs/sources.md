# Primary sources and freshness

Last checked during the pilot/package preparation: **2026-12-03–04**.
UI labels, product names, registration methods and plan limits can change.
Source documentation is not a substitute for the evidence matrix.

| Topic | Primary source |
|---|---|
| OpenClaw relay, commands, grants, wait limits, privacy | https://docs.openclaw.ai/plugins/mcp-relay |
| Relay live OAuth metadata | https://mcp.openclaw.ai/.well-known/oauth-authorization-server |
| Relay privacy | https://mcp.openclaw.ai/privacy |
| Claude add custom connector | https://claude.com/docs/connectors/custom/add-unlisted |
| Claude OAuth/PKCE/manual public clients | https://claude.com/docs/connectors/building/authentication |
| Grok Bot MCP | https://docs.grok.com/grok-bot/mcp |
| Grok Bot Connect apps UI | https://docs.grok.com/grok-bot/computer-and-apps#connect-an-app |
| Cursor MCP | https://cursor.com/docs/context/mcp |
| OpenAI custom MCP setup | https://developers.openai.com/api/docs/guides/custom-mcp-server |
| OpenAI plugin authentication | https://developers.openai.com/plugins/build/auth |
| Hosted CIMD issue report | https://github.com/openclaw/openclaw/issues/193979 |

Cursor's MCP documentation redirected to Grok Build's Agents Window MCP docs at
verification time. The configuration recipe here is the pilot's Cursor path;
do not infer a product migration or silently change a user's existing app.

Private pilot receipts informed the sanitized matrix; they are deliberately not
published. “Independently observed” means checked against actual tool/GUI/Gateway
results by the pilot assistant, not an independent third-party security audit.

## Skill distribution sources

- [OpenAI skill authoring and discovery](https://learn.chatgpt.com/docs/build-skills)
- [Claude custom skill ZIP and testing](https://claude.com/docs/skills/how-to)
- [Grok Bot private skills](https://docs.grok.com/grok-bot/skills-routines-and-automations)
- [Cursor skill docs](https://cursor.com/docs/context/skills) (currently redirects to Grok Build)

Reuse check: the existing local MCP-to-A2A bridge and steipete's MCP tooling
solve transport/delegation implementations, not this five-client onboarding and
shared-agent consultation policy. This kit borrows the official relay and Agent
Skills format; it adds no custom transport or dependency installer.
