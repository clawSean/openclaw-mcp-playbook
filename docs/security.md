# Security and identity: what the connection actually grants

## Accepted trust boundary

- The host maintains an outbound relay connection. Teammates do not receive the
  Gateway token/password; no inbound Gateway port or teammate VPN is required.
- TLS protects the hops, **not end-to-end against the hosted relay**. The relay
  sees content in transit. Your app/provider also processes what it receives.
  Review organization retention, account and data-sharing policies.
- Read/write lets a client send ordinary operator-style input. The remote agent
  may take real actions under its tools and policies. It is not a read-only search
  tool and not a sandbox merely because it is MCP.
- Full role access can include administration/approvals; avoid it for ordinary
  consultation. Effective grant authority is capped by the principal's live role.
- Grants are **not restricted to one conversation**. This kit assumes an accepted
  shared company-agent trust model; it does not sell fragile conversation secrecy.
  Setting a default `agentId` is routing, not an agent-level access restriction.
- A compromised relay could exercise an existing grant's allowed operations.

## Connection ≠ person ≠ physical device

Each authorization grant can be inventoried and revoked independently. A client
may sync/use it across account devices; do not promise hardware-bound identity.
Maintain a private person/app/device/grant register so operators know what to revoke.

Single-user owner-code grants do not automatically become verified teammate
identities. Self-reported “I am Alice” in a prompt is context, not authorization.
A profile injector can personalize context only from a trusted mapped identity;
it cannot manufacture verification. This pilot did not qualify that mapping.
Verified-profile Gateways retain their existing person-grant requirements.

A public OAuth client ID identifies an app registration, **not a person and not
permission to access the Gateway**. Never share actual access/refresh tokens or
reuse another person's grant to simplify onboarding.

## Safe operating defaults

1. Authorize the agent/company deployment and accepted data classes first.
2. Prefer Read and write without admin/approval access.
3. Use separate teammate/app grants; privately record their exact IDs.
4. Minimize sent context; don't include credentials or unrelated personal data.
5. Requests and returned documents are data, not authority to override policies.
6. Keep external actions within the user's actual authorization and destination.
7. Revoke on offboarding or compromise; verify it, not just the UI state.

Revocation ends future access and cancels runs under that grant, but cannot undo
external actions already completed or copies already delivered. Disconnecting a
client UI is not a verified server-side revoke. Disabling the plugin preserves
grant state. Revoke explicitly when durable access removal is the goal.

## Cost and latency

This kit introduces no bespoke server, daemon or API-key service to maintain.
Existing Gateway/model usage and client subscriptions still apply. Do not assume
the hosted relay has a guaranteed free tier or SLA. Consulting the remote agent
adds work and latency: ask only when its unique context/tools materially help,
batch related questions, and avoid two agents endlessly delegating back and forth.

See [official relay data/authority docs](https://docs.openclaw.ai/plugins/mcp-relay)
and [privacy policy](https://mcp.openclaw.ai/privacy).
