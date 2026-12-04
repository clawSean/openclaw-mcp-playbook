# Claude: manual public OAuth client workaround

## When to use this

You entered `https://mcp.openclaw.ai/mcp`, selected OAuth, and the relay fails
**before pairing** with “Unable to validate the client metadata document.”
The pilot reproduced this even after selecting automatic DCR. A manual client
registration worked; it does not fix the upstream hosted validator.

Tracked report: [OpenClaw #193979](https://github.com/openclaw/openclaw/issues/193979).
The exact hosted validation failure remains unproven. Do not restart the Gateway,
remove authentication, or keep re-adding the connector to chase this error.

## Operator: prepare the approved Claude integration

An authorized setup operator should inspect the relay's advertised
[OAuth metadata](https://mcp.openclaw.ai/.well-known/oauth-authorization-server).
At verification time it advertises `/oauth/register`, authorization code + refresh
and PKCE S256. This **POST creates a client registration**; do not blindly retry
an uncertain response. Save its response locally, outside any public repository.

Replace the display name below; preserve the exact Claude callback:

```sh
umask 077
registration_dir="$HOME/.config/openclaw-client-records"
mkdir -p "$registration_dir"
chmod 700 "$registration_dir"
response="$(mktemp "$registration_dir/claude.XXXXXX")"
curl --fail-with-body --silent --show-error \
  --output "$response" --write-out 'HTTP %{http_code}\n' \
  https://mcp.openclaw.ai/oauth/register \
  -H 'Content-Type: application/json' \
  --data '{
    "client_name": "Company agent - Claude",
    "redirect_uris": ["https://claude.ai/api/mcp/auth_callback"],
    "grant_types": ["authorization_code", "refresh_token"],
    "response_types": ["code"],
    "token_endpoint_auth_method": "none"
  }'
printf 'Registration response saved privately to %s\n' "$response"
```

Check for success (pilot: HTTP 201), copy the returned `client_id`, and retain the
registration record. Inspect the saved JSON locally; copy only its `client_id`.
If the POST failed or its outcome is uncertain, stop and diagnose before retrying.
The pilot returned a public client ID without a client
secret. If a response differs, inspect the current documentation before use;
never publish possible secrets or registration-management tokens.

## Teammate: connect with the prepared client ID

1. Edit/add the remote connector; full endpoint above, authentication **OAuth**.
2. Under **OAuth client**, choose **Use your own OAuth client**.
3. Enter the returned client ID. Leave **Client secret and Extra headers blank**.
4. Save → Connect. Verify app name and the return host `claude.ai`.
5. Enter a fresh code issued by the intended Gateway. Use Read and write access,
   not admin/approval authority by default.
6. Finish **Connect and open desktop app**. Verify discovery and a real tool-backed
   reply, then run the relevant [lifecycle tests](verification.md).

The operator supplies this public ID to teammates using the approved Claude
integration; each still authorizes their own grant. Most teammates need only
the UI steps, not a shell command. An expired pairing code needs a new code,
not a new app registration.

Use a company-labelled registration for a company rollout. The registration
identifies the app integration; each teammate still authorizes their own grant.
It is not a substitute for pairing and is not a verified human identity.
Do not reuse it in Grok, Cursor or an unrelated callback. Registration reuse is
subject to the relay lifecycle; retain the record, not a promise it lasts forever.

## Security meaning

`token_endpoint_auth_method: none` means **public OAuth client**, not anonymous
access to the agent. A client ID is not an access token or password. Claude's
current docs specify PKCE S256; the exact HTTPS callback, authorization flow,
pairing and selected grant remain in place. No fake/shared client secret or
Gateway token is needed. This changes app registration, not the grant's authority.

This is a reasonable documented registration method for a company-approved
pilot. It is not an independent security audit, end-to-end encryption against
the relay, or proof that token refresh/revocation work in every app version.

Sources: [Claude OAuth](https://claude.com/docs/connectors/building/authentication),
[custom connector](https://claude.com/docs/connectors/custom/add-unlisted),
[relay security](https://docs.openclaw.ai/plugins/mcp-relay).
