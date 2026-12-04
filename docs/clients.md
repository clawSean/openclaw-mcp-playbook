# Connect your app

Use the exact server URL `https://mcp.openclaw.ai/mcp`. **OAuth stays enabled.**
Do not paste a Gateway token, use No sign-in, or add an Authorization header to
avoid an OAuth error. Ask the Gateway operator for a fresh code only when the
pairing page is ready. Menus reflect the pilot/current documentation, not a
promise that every plan/version uses identical labels.

## Codex desktop / CLI

In your ordinary user profile (not an agent-managed isolated `CODEX_HOME`):

```sh
codex mcp add company-agent --url https://mcp.openclaw.ai/mcp
codex mcp login company-agent
```

CLI and desktop share MCP configuration. Inspect any existing `company-agent`
entry first; preserve other servers and do not create duplicates. Login opens
the relay's connection page. Pair, return to Codex, discover the tools and send
the [canary request](verification.md#first-round-trip).

## ChatGPT web

1. Open [ChatGPT Plugins](https://chatgpt.com/plugins), then **+ → Add custom MCP server**.
2. Name it for your agent. Choose **Server URL**, not Tunnel; enter the full URL.
3. Choose **OAuth**. In advanced settings set **Registration method → Dynamic
   Client Registration (DCR)** if the default metadata-document route fails.
4. Keep `claw` selected; leave Base scopes and custom headers empty for this recipe.
5. Complete pairing, install/enable the connector in the chat, explicitly ask it
   to contact the agent, and verify a real returned result.

The pilot's CIMD error was avoided by selecting DCR. This is not proof that
metadata validation is repaired or that every ChatGPT account exposes this UI.
If the custom connector option is absent, check plan/workspace admin settings
and current [OpenAI instructions](sources.md), not the chat-composer plus button.

## Claude Desktop

1. Open **Plugins → Add → Add custom connector** (some versions call it Connectors).
2. Enter a name and the full URL; authentication **OAuth**.
3. If normal registration works, complete pairing. If you get **Unable to validate
   the client metadata document**, use the [verified manual-client recipe](claude-oauth.md).
   Repeated deletion/re-adding and selecting automatic DCR did not reliably help
   in the pilot.
4. Complete **Connect and open desktop app**, then verify tools and a real reply.

“Sign-in required” describes the connector's authentication type; it does not
mean your Claude account is signed out. Organization policy may require an owner
to add the connector first. Local stdio configuration or Claude Code CLI success
is **not** proof of this Desktop remote-connector path.

## Grok Bot

1. **Connect apps** in the sidebar → **Add a custom connector** at the bottom.
2. Name the agent; choose **Remote HTTPS** and the full URL.
3. Leave HTTP headers, Client ID and Client secret blank initially.
4. **Add plugin → Authenticate/Authorize**; complete pairing with a fresh code.
5. Ask a Bot to contact the agent and verify the result.

The connection is available to all Bots on that Grok account. Do not reuse the
Claude client ID: it has a different registered callback. If Grok's OAuth fails,
capture the non-secret error and observed callback for diagnosis; don't invent
headers or disable authentication.

## Cursor

Open global `~/.cursor/mcp.json` (or use `.cursor/mcp.json` for one project).
If no servers exist, this is the whole file:

```json
{
  "mcpServers": {
    "company-agent": {
      "url": "https://mcp.openclaw.ai/mcp"
    }
  }
}
```

If servers already exist, **merge only the `company-agent` entry inside
`mcpServers`**. Save; open the MCP/Customize panel and choose Connect/Authenticate.
Leave headers and custom client credentials unset initially. Pair with a fresh
code, then verify tool use from the Agent. Don't reuse another app's client ID.

## Finish in every app

If ChatGPT/Codex has several linked Gateways, opening a Gateway's UI does not
necessarily change the tools' target. In the embedded identity menu choose
**Gateway → Set as primary**, or **Gateways → Your Gateways → Set primary**, for
the intended company Gateway. Then use a new conversation and a harmless canary
before sending company content. Other clients must likewise verify their target.

A Connected badge proves less than a useful reply. Use [verification](verification.md),
then add the [consultation instructions](customization.md) so the app knows when
to use its new connection. Installing the connector alone does not teach that.
