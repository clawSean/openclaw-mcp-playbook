# OpenClaw MCP Playbook

![Type](https://img.shields.io/badge/type-guide_%2B_skills-blue)
![Transport](https://img.shields.io/badge/transport-official_MCP_relay-purple)
![License](https://img.shields.io/badge/license-MIT-green)

Use your preferred AI app to consult a shared OpenClaw agent's memory, context,
and tools—without giving the app a Gateway admin token or exposing a Gateway port.

**This is a setup guide and instruction kit, not a server or new protocol bridge.**
The connection uses the bundled OpenClaw MCP Relay. No A2A adapter, Cloudflare
Tunnel, teammate VPN, or Team Gateway migration is required for the single-user
owner-authorized pairing route described here.

## Start here

1. **Gateway operator:** [enable the relay once](docs/gateway.md).
2. **Teammate:** [connect your app](docs/clients.md): Codex, ChatGPT, Claude
   Desktop, Grok Bot, or Cursor.
3. **Both:** [prove a real round trip](docs/verification.md), not just a green badge.
4. **Teammate:** [install and customize consultation instructions](docs/customization.md).

Server URL for every app:

```text
https://mcp.openclaw.ai/mcp
```

Pairing codes come from the **agent's own Gateway**, are single-use, and expire
in ten minutes. A code from a personal agent does not connect you to a company agent.

## What you get—and what you don't

Your app asks the remote agent to retrieve context or do authorized work. The
remote agent uses its own skills, memory and integrations and returns an answer.
**It does not copy the agent's brain into your app.** Another agent turn adds
latency; neither MCP nor A2A eliminates that. No speed benchmark is claimed.

The shared-agent model is appropriate only when your organization accepts the
agent's visibility and action permissions plus the hosted relay's data handling.
[Read the security boundary](docs/security.md) before connecting company data.

## Pilot status

As of **2026-12-04**, the pilot operator reports that all five clients work.
Codex's round trip, follow-up, tool use, unfinished-result retrieval and grant
revocation were independently observed. Claude's manual-client OAuth, discovery
and memory-backed reply were independently observed. ChatGPT, Grok Bot and
Cursor have user-reported success, not the same complete test evidence.

**Claude uses a working manual-OAuth-client workaround**, not a repaired upstream
metadata-validation path. [Exact procedure](docs/claude-oauth.md).
Clawdia/company deployment and per-client lifecycle checks are still rollout work.
See the [evidence matrix](docs/verification.md#evidence-matrix).

## Skills to take with you

- [Generic consultation skill](skills/consult-openclaw/SKILL.md)
- [Clawdia-at-work draft](examples/consult-clawdia/SKILL.md)
- [Private company-handoff template](examples/company-handoff.md)
- [Think Tank recommendations incorporated](docs/review.md)

These files are not installed by cloning this repository. Customize the target,
scope, sharing boundary and action policy, then follow your app's installation
route. The company example is generated from the same canonical workflow.

## Contents

- [Gateway setup and offboarding](docs/gateway.md)
- [Five client recipes](docs/clients.md)
- [Claude OAuth workaround](docs/claude-oauth.md)
- [Security and identity](docs/security.md)
- [Verification and troubleshooting](docs/verification.md)
- [Skill customization and distribution](docs/customization.md)
- [Primary sources](docs/sources.md)

This repository publishes no credentials, access grants, personal conversation
records, or production configuration. Instructions are version-sensitive; check
current official docs when the UI or tool schema differs.

## Maintain or validate the kit

Python 3.9+; no third-party Python dependencies or network calls required:

```sh
python3 scripts/build.py --check
python3 scripts/check.py
python3 -m unittest discover -s tests -v
```

After changing the company profile or common workflow, run `python3 scripts/build.py`.
These checks validate files and drift, not live auth or model behavior.
