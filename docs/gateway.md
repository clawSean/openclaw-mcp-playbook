# Gateway operator: enable once, pair separately

## Prerequisites

- A working, current OpenClaw Gateway with the bundled `mcp-relay` plugin.
- The owner's authority to activate the plugin and approve access.
- Outbound internet access; the host must stay awake/reachable for agent work.
- Company acceptance of the [data/authority boundary](security.md).

Teammates need a compatible app/account and a permitted custom connector.
Account plans and organization admin controls may affect availability. This kit
adds no custom hosting service; existing app/model/network costs still apply.
It does not guarantee the hosted relay's future price or availability.

## Enable

On the Gateway host, through an authorized operator surface:

```sh
openclaw plugins enable mcp-relay
openclaw mcp-relay status
```

Verify the relay is connected. Follow the command's actual reload/restart guidance;
obtain the required owner authorization before restarting. One pilot needed one
supervised restart after hot activation failed. That is **not** a reason to restart
an already-working Gateway or update its runtime.

Default relay origin is `https://mcp.openclaw.ai`; the client endpoint is that
origin **plus `/mcp`**. They are different fields. No public Gateway port is needed.
If the desired agent isn't the default, inspect its actual configured ID and set
`plugins.entries.mcp-relay.config.agentId` through the supported configuration
surface. This is only a default for new conversations—not an access restriction
to that agent or its conversations. Approve only a Gateway whose principal-visible
data and actions are appropriate for these users. Preserve unrelated configuration.

## Pair a teammate's app

**Choose the correct ownership branch first:**

- **Single-user Gateway / accepted shared-owner trust:** the operator issues
  a scoped owner-grant code for each teammate/app. It is not verified person identity.
- **Verified-profile Gateway:** each teammate signs in as themselves and creates
  or approves their own person grant in Connected apps. An administrator's
  approval belongs to that administrator, not automatically the teammate.
  Do not bypass these existing identity requirements.

Then:

1. Teammate sets up the [client](clients.md) until the relay pairing page is ready.
2. The appropriate authorizer opens **Settings → Connected apps → Pair with code**.
3. Choose **Read and write**, unless a separately justified workflow needs more.
   Do not select Full role access merely to ask the agent to work.
4. Send the fresh code privately to the intended teammate. It expires in ten
   minutes and can be consumed only once; don't put it in docs or a team channel.
5. Teammate checks the app name and return host, chooses **Use a pairing code**,
   enters it and connects. Gateway URL is not needed for this code route.
6. Operator records person, app/account, device, exact grant ID, access level and
   date in a **private** access register. A display name alone may be ambiguous.
7. Verify the [round trip](verification.md). Repeat authorization per app/account,
   without copying tokens across clients or people. Account-synced devices/Bots
   may share a grant; separate pairing is not a hardware-identity guarantee.

On a single-user Gateway, `openclaw mcp-relay pair --json` is also supported.
It returns code, expiry and MCP URL. Inspect the resulting grant's scope ceiling
before real use; the UI is the explicit access-selection route in this guide.
On verified-profile Gateways the CLI refuses person-less grants; use the UI.

## Inspect and revoke

```sh
openclaw mcp-relay status --json
openclaw mcp-relay grants --json
openclaw mcp-relay revoke <grantId>
```

Replace `<grantId>` with the exact privately recorded grant. These operate on the
running Gateway and require the appropriate operator permissions. Connected apps
also supports revocation. Verify the selected grant before revoking it.

Offboarding: revoke that person's relevant grants, test that further access is
rejected, and check another authorized grant still works. Re-pairing is a new
explicit authorization. Revocation cannot undo already-completed external work
or erase copies already received by the client.

Disabling the plugin disconnects everyone but **preserves grants**. Revoke first
if access must stay removed when the plugin is enabled again. Don't use a broad
plugin disable for an individual offboarding task.

## Company handoff

Configure the company Gateway, not a personal pilot Gateway. Choose the actual
company agent. Use company-labelled OAuth registration where needed, company-
approved app accounts, private grant records, and company-issued pairing codes.
No infrastructure migration is required solely to use this guide, but verified
person identity is a separate requirement from a distinct revocable connection.
