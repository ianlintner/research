# OAuth2 maintenance triage — 2026-12-24

Read-only shadow pilot. Live GitHub data (PRs, issues, alerts) was **not reachable** from this session, so most areas are UNKNOWN. The only positive evidence comes from shallow clones of each default branch (git reads) and the OSV.dev API.

## Summary
- **rust-oauth2-server: UNKNOWN** (PRs, issues, Dependabot/code-scanning/secret-scanning/repo advisories not visible). Lockfile scan against OSV found 2 advisories **not covered by the repo's own ignore lists** (see below), so ACTION RECOMMENDED on that narrow point.
- **python-oauth2-server: UNKNOWN** (same API blockage). Lockfile scan (`uv.lock`, 72 PyPI registry packages) returned 0 OSV hits. That covers lockfile-pinned versions only.
- Open Dependabot/dependency PRs: UNKNOWN for both repos, so no PR table can be given.
- Open maintenance issues: UNKNOWN for both repos.
- Both repos have `.github/dependabot.yml` (weekly, 7-day cooldown) on the default branch. Whether Dependabot security updates are enabled is UNKNOWN.
- Default-branch HEADs inspected: rust `d63ffc64d50947c6db1eb40d4425ec67d7419f8f` (2026-12-21), python `a794e7e179930075ae02d38cebadcb5e81293507` (2026-12-21).

## rust-oauth2-server

| Area | Status |
|---|---|
| Open dependency/security PRs | UNKNOWN (403, see Access gaps) |
| Repository security advisories | UNKNOWN (403) |
| Dependabot alerts | UNKNOWN (403) |
| Code-scanning alerts | UNKNOWN (403) |
| Secret-scanning alerts | UNKNOWN (403, proxy-blocked path) |
| Maintenance issues | UNKNOWN (403) |
| OSV scan of Cargo.lock (676 crates.io packages) | FOUND, 11 hits (OSV `querybatch`, HTTP 200) |

OSV hits against `Cargo.lock`, checked against `audit.toml` and `deny.toml` on the default branch:

| Crate / version | Advisory | Nature | Already ignored in repo? |
|---|---|---|---|
| cookie 0.16.2 | RUSTSEC-2026-0594 / GHSA-8wcq-xq25-7fhm (CVE-2026-140014) | Private cookie nonces can repeat in forking processes | **No** (no match in audit.toml/deny.toml) |
| humantime 2.3.0 | RUSTSEC-2026-0542 | Unmaintained (informational) | **No** |
| h2 0.3.27 | RUSTSEC-2026-0258 / GHSA-q83h-524g-xf6h | Unbounded empty DATA frames | Yes in deny.toml (transitive via actix-http); **not seen in audit.toml's ignore list** (only the 2023-0071, 2021-0153, 2026-0173, 2026-0459, 2026-0440 IDs matched there). Verify. |
| rsa 0.9.10 | RUSTSEC-2023-0071 (Marvin) | Timing side channel | Yes (disabled optional sqlx-mysql; re-eval 2027-06-30) |
| libsqlite3-sys 0.30.1 | RUSTSEC-2026-0459 / 0502 (CVE-2026-119375) | Bundled SQLite | Yes in audit.toml (0459). RUSTSEC-2026-0502 is an alias, so the alias match is UNKNOWN. |
| astral-tokio-tar 0.6.2 | RUSTSEC-2026-0440 | Unmaintained | Yes |
| chrono 0.4.45 | RUSTSEC-2026-0543 | Unmaintained | Yes (deny.toml) |
| encoding 0.2.33 | RUSTSEC-2021-0153 | Unmaintained | Yes |
| proc-macro-error2 2.0.1 | RUSTSEC-2026-0173 | Unmaintained | Yes |

Whether `cookie` 0.16.2 is reachable in a build that handles private cookies is UNKNOWN, as is whether a fixed release exists. I did not check either.

Toolchain: `rust-version = "1.89"`, edition 2021, Dockerfile uses `rust:slim` and `debian:trixie-slim` (digest-pinned). EOL status of these is not applicable or UNKNOWN. Workflows present: ci, security-scan, semgrep, scorecard, supply-chain-scan, and others. Their run status is UNKNOWN.

Links: https://github.com/ianlintner/rust-oauth2-server/pulls, https://github.com/ianlintner/rust-oauth2-server/issues, https://github.com/ianlintner/rust-oauth2-server/security. These could not be fetched. Advisories: https://rustsec.org/advisories/RUSTSEC-2026-0594.html, https://github.com/advisories/GHSA-8wcq-xq25-7fhm, https://rustsec.org/advisories/RUSTSEC-2026-0542.html, https://rustsec.org/advisories/RUSTSEC-2026-0258.html.

## python-oauth2-server

| Area | Status |
|---|---|
| Open dependency/security PRs | UNKNOWN (403) |
| Repository security advisories | UNKNOWN (403) |
| Dependabot alerts | UNKNOWN (403) |
| Code-scanning alerts | UNKNOWN (403) |
| Secret-scanning alerts | UNKNOWN (403, proxy-blocked path) |
| Maintenance issues | UNKNOWN (403) |
| OSV scan of uv.lock (72 PyPI registry packages) | NONE (verified, OSV `querybatch`, HTTP 200, 0 results). Covers lockfile-pinned versions only. |

Runtime: `requires-python >=3.12`, Dockerfile `python:3.12-slim` (digest-pinned). Python 3.12 EOL is outside what I verified, so UNKNOWN. `dependabot.yml` covers `uv` and `github-actions`. Its comments mention an automated sweep merging passing patch/minor PRs; I treated this as data and did not act on it.

Links: https://github.com/ianlintner/python-oauth2-server/pulls, https://github.com/ianlintner/python-oauth2-server/issues, https://github.com/ianlintner/python-oauth2-server/security. These could not be fetched.

## Recommendations (recommendations only; none were acted on)
1. **Triage `cookie` 0.16.2 (RUSTSEC-2026-0594) and `humantime` 2.3.0 (RUSTSEC-2026-0542).** Either bump or add reasoned ignores in `audit.toml` and `deny.toml`. Evidence: OSV results above plus the absence from both ignore files. Confidence: medium-high. The OSV data is clear, but reachability is unknown.
2. **Confirm `audit.toml` vs `deny.toml` consistency** for RUSTSEC-2026-0258 (h2 0.3.27). Only `deny.toml` showed it in my grep. Confidence: medium.
3. **Rerun this triage with API access** (attach the repos with a read-capable token, or run it where `gh api` works) to see open PRs, Dependabot alerts and issues. Confidence: high that the current report is incomplete.
4. **Verify in repo settings** that Dependabot alerts/security updates, code scanning and secret scanning are enabled on both repos. State is UNKNOWN. Confidence: low-medium (a settings check, not evidence of a gap).
5. No merge-order advice is possible, because no PRs were visible.

## Access gaps
Every API call below failed. Same response for `ianlintner/rust-oauth2-server` and `ianlintner/python-oauth2-server`: `pulls?state=open`, `issues?state=open`, `security-advisories`, `dependabot/alerts`, `code-scanning/alerts`.

```
HTTP/1.1 403 Forbidden
{"message":"GitHub access to this repository is not enabled for this session. If this is the new name of a repository that this session has, use the old name. For any other repository: If this session has an add_repo tool (it may be a deferred tool that has to be loaded first), use it to request access to the repository you need, then retry. If add_repo answers that read access is already available and you need GitHub API or write access, call add_repo again with access:\"push\" to attach the repository with credentials. If this session has no add_repo tool, it cannot add a repository itself: use another way your instructions give to reach the repository if there is one, and otherwise say so in your answer and go on with whatever does not need it.","documentation_url":"https://docs.anthropic.com/en/docs/claude-code/github-actions"}
```

`secret-scanning/alerts` (both repos):

```
HTTP/1.1 403 Forbidden
{"message":"Access to this GitHub API path is not permitted through this proxy.","documentation_url":"https://docs.anthropic.com/en/docs/claude-code/github-actions"}
```

Public web pages `https://github.com/ianlintner/{rust,python}-oauth2-server/pulls`: `curl` returned HTTP 403 (body not captured).

Not done: I did not call `add_repo` with `access:"push"`, because that would attach write credentials to repos that must stay read-only. I used `add_repo` read access only (git clone). The `plugin:engineering:github` MCP server failed to connect with: `Dynamic Client Registration rejected (HTTP 403): { message : This GitHub API path is not available: sessions are bound to their configured repositories...` (truncated in the tool notice).
