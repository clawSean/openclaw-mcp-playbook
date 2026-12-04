# Think Tank review and design decisions

Completed 2026-12-04. Three blind, context-separated same-model reviewers worked
from one neutral public-safe packet: Evidence Auditor, User/Outcome, and
Systems/Compatibility. The parent read all three saved reports, checked deciding
claims against official sources, and synthesized the recommendations. This is
not diverse-provider consensus, a security audit, or live company deployment proof.

## Claim/decision ledger

| Finding | Kind / evidence | Decision |
|---|---|---|
| Official relay already supplies needed transport | Documented behavior + pilot evidence | Keep it; don't build a bridge/server |
| Default agent and connector labels do not isolate authority | Official relay docs | Explain actual target and primary Gateway before company content |
| Person grants must be approved as the actual person | Official relay docs | Put verified-profile branch before single-user pairing steps |
| Codes can expire during app setup | Documented expiry + onboarding judgment | Prepare app/registration first; issue code just in time |
| Claude manual public client preserves normal OAuth/grants | Claude docs + pilot evidence | Publish as scoped workaround, not upstream fix |
| Registration response can be lost or inadvertently logged | Operational inference | Save privately with restrictive permissions and show HTTP status |
| Every teammate need not run lifecycle drills | UX judgment | Separate Connected, Useful, and operator-owned lifecycle qualification |
| Automatic consultation can waste time or overshare | Design judgment | Explicit/material-gap triggers, four target-profile fields, no always-ask rule |
| Async resend can duplicate external work | Relay behavior + failure analysis | Send once, retrieve exact same run, preserve uncertain outcomes |
| Remote evidence does not grant new authority | Policy boundary | Keep read/advice default; preserve genuinely authorized writes |
| Instruction content is portable; install mechanisms differ | Official host docs | Per-host instructions and an honest manual fallback; no universal installer claim |

No pivotal conflict required a second debate round. The design reviewer treated
the missing skill as a release blocker; it was an intentionally pending stage
of the package, completed after that advice. Other priorities converged on narrow
clarifications, not a different architecture.

## Resulting implementation

- One canonical `consult-openclaw` instruction-only workflow.
- Generated Clawdia work variant from four company-profile fields.
- Exact app recipes and Claude operator/teammate division.
- Public evidence matrix, rollout tiers, private access-register template.
- Static package validation and synthetic behavior cases; no credentials in skills.

Strongest simpler alternative: paste the same body as task/project instructions.
It loses automatic skill discovery/version management, but is sufficient where
an app cannot import a standalone skill. A new plugin/server is not required.

Revisit this recommendation if the hosted relay's trust/availability no longer
meets company needs, a client cannot support the required authenticated flow,
or the organization needs verified per-person authorization beyond owner grants.
A new agent-to-agent workflow may separately justify A2A; it doesn't retroactively
invalidate the working MCP client route.

## Still unproven

Full refresh/reconnect/revocation behavior per client; the actual company Gateway;
profile-injector identity mapping; automatic skill activation and useful routing
in each installed app. Existing documented capabilities and pilot success remain
useful without overstating these gaps. See [verification](verification.md).

Private panel reports and delivery receipts are retained locally but excluded
from this public repository; this is the public-safe decision record.

## Offline validation results

- Generated Clawdia workflow matches the generic execution contract byte-for-byte
  after its target profile. Static checks validate links, JSON examples, skill
  metadata, reading budgets and private-identifier guardrails.
- A fresh context-separated assistant walked through 18 synthetic cases using
  the final skills, without reading the expected-answer file. Parent comparison
  found all 18 aligned with the stated routing, async, authority and evidence
  criteria. This is an offline scenario walkthrough, **not** actual tool calls
  or measured automatic activation in Codex/Claude/Grok/Cursor/ChatGPT.
- Cases include unnecessary consultation, explicit consultation, authorized and
  ambiguous writes, unknown send outcome, same-run retrieval, wrong target,
  stale evidence, prompt injection, claimed identity, approval stalls and loops.
