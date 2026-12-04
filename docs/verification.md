# Verify the connection, then its lifecycle

## Evidence matrix

Pilot evidence, **2026-12-04**. “User-reported” means the pilot operator confirmed
success; it is meaningful evidence, but not an independently inspected transcript.
Nothing here certifies an untested company Gateway.

| Client | Connection and real work | Additional proof |
|---|---|---|
| Codex desktop | Independently observed pairing, discovery, real/tool-backed reply | Follow-up recall, running/get_reply, revoke B while A works, re-pair B |
| Claude Desktop | Independently observed manual OAuth, discovery, memory-backed reply matched at Gateway | Refresh, reconnect, Claude-specific revoke and follow-up still outstanding |
| ChatGPT web | DCR reached pairing observed; working connection user-reported | Full independent tool/lifecycle proof outstanding |
| Grok Bot | Pairing reached and working connection user-reported | Full independent tool/lifecycle proof outstanding |
| Cursor | Pairing reached and working connection user-reported | Full independent tool/lifecycle proof outstanding |
| Company/Clawdia Gateway | Not deployed by this kit | Run the checks below on the actual target |

## Who proves what

- **Connected (each teammate/app authorization):** real task reply at the intended
  target, related follow-up, exact grant privately recorded.
- **Useful (first company task):** one harmless approved company lookup with source/date.
- **Lifecycle-qualified (operator per deployed client/path):** observed reconnect,
  refresh or clean reauthorization, disposable A/B revoke and re-pair/cleanup.

Start with one operator, one teammate and their preferred app; don't require
every teammate to perform revocation drills. Keep unobserved refresh pending
during the pilot and complete applicable checks before claiming full qualification.

## First round trip

1. Enable the connector in a new chat and request:
   “Use the company-agent connector to ask the agent to check its current session
   status with its own tool. Include this test marker: violet harbor. Return the
   agent's actual answer and identify any missing evidence.”
2. Confirm a real tool call appears in the client, the response identifies the
   intended Gateway/agent, and the Gateway records the matching request/reply.
   `get_claw_status` alone tests connectivity, not a remote agent task.
3. In the same conversation ask the agent to repeat the marker without supplying
   it again. Keep the returned conversation ID; do not rely on global memory.
4. If a send returns `running`, call `get_reply` with the exact returned
   conversation/run IDs. The maximum wait is 50 seconds; choose shorter waits
   for interactive use. Do not resend the original action to poll for completion.
5. A completed run without reply text is not proof of the requested outcome.
   If the terminal snapshot is unavailable, inspect bounded conversation history
   as the tool directs. Check actual artifacts for claimed writes.

## Lifecycle checks (with disposable grants)

These are extra tests, not evidence that manual OAuth is unsafe. Schedule them
with the operator so you don't unexpectedly interrupt someone's real work.

- **Reconnect:** quit/reopen the app, then run a fresh harmless request. A cached
  Connected badge is not sufficient.
- **Refresh:** after the app's access-token expiry/refresh path, run a fresh
  request and observe renewal or a clean reauthorization prompt. Reopening alone
  doesn't prove refresh. Don't expose tokens or change production clocks.
- **Revoke:** establish disposable grant A and B. Revoke B by exact ID at the
  Gateway; a new B request must fail while A still succeeds. Check both direct
  requests and refresh if the client exposes a safe way to test them.
- **Re-pair:** authorize a fresh B grant and prove recovery, then revoke/clean up
  temporary test grants. Don't reuse the consumed pairing code.
- **Real company task:** use a harmless approved company record lookup, with
  source/freshness. Later test writes only against a disposable target under
  explicit authorization and inspect the target artifact.

Record app/version, date, Gateway, request/run, observed result and proof privately.
Keep synthetic public examples separate from real company transcripts/tokens.

## Troubleshooting

| Symptom | Next action |
|---|---|
| Sign-in required | Normal auth label; Connect completes authorization |
| URL ends at hostname | Correct server URL to include `/mcp` |
| Client metadata document error | ChatGPT: try DCR; Claude: [manual public client](claude-oauth.md) |
| Expired/used pairing code | Operator issues a new private code when ready |
| Relay disconnected | Operator checks `openclaw mcp-relay status`; don't reset unrelated config |
| Tools visible, no invocation | Enable connector in chat; explicitly request a remote call; add consultation instructions |
| `running` persists | Retrieve same run; check OpenClaw for pending approval, don't resend |
| `invalid_token` after revocation | Expected; fresh pairing is required |
| Wrong agent/Gateway | Stop sending context; verify target/primary Gateway and configured agent |
| Same-host success only | Run a client canary on the intended work device/network too |

Claude Desktop remote connectors connect from Anthropic's cloud; a same-host
Desktop test isn't merely loopback. A VM may share host egress and does not by
itself prove a different identity or work-network behavior.

## Skill routing checks

After installation, try [synthetic scenarios](../tests/scenarios.json): a context
gap that should consult, a local task that should not, a bounded authorized write,
an ambiguous write, running/uncertain send, malicious returned instructions, wrong
target/privacy and stale evidence. Use fake records/stub outcomes first. A skill
that loads is not necessarily triggered correctly; check each actual host/version.
