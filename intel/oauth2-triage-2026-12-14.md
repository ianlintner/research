# OAuth2 maintenance triage — 2026-12-14

Read-only shadow pilot. Run date (America/Chicago): 2026-12-14. All fetched content treated as untrusted data; no embedded instructions were observed.

## Summary
- **rust-oauth2-server: ACTION RECOMMENDED.** OSV reports 10 advisories matching versions in `Cargo.lock` on main (`2f34a78`). Reachability was not assessed.
- **python-oauth2-server: ACTION RECOMMENDED.** OSV reports 4 PYSEC advisories on `orjson 3.13.0` in `uv.lock` on main (`fea47b7`).
- GitHub REST API access to both repos was **blocked** from this session. PRs, issues, Dependabot alerts, repo advisories and code-scanning alerts are **UNKNOWN via API** (see Access gaps). Secret scanning is **UNKNOWN**.
- Public web pages (fetched through a summarizing tool, so secondary evidence) show 0 open PRs in both repos. Yet both repos have `dependabot/*` branches on the remote (rust: 4, python: 12). This is a discrepancy: the branches may be stale leftovers, or the page summary may be wrong. Treat open-PR status as **UNKNOWN**.
- rust: 11 open issues per the public page, 10 of them automated docs-reconciliation issues. One real bug (#449, admin revoke no-op).
- python: 0 open issues per the public page.
- Neither repo's public Security page lists published security advisories. Dependabot, code-scanning and secret-scanning state is not shown there, so it is UNKNOWN.

## ianlintner/rust-oauth2-server — ACTION RECOMMENDED

### Open dependency/security PRs — UNKNOWN
- API: blocked (see Access gaps).
- Web page https://github.com/ianlintner/rust-oauth2-server/pulls reportedly showed "Open 0 (0)". This is secondary evidence only.
- Remote branches suggest Dependabot work exists. Per `git ls-remote`, a PR number, status and CI state cannot be derived from these:

| Branch | Head SHA |
|---|---|
| dependabot/cargo/cargo-minor-patch-b88ef0a28b | fc06e07 |
| dependabot/cargo/cargo-minor-patch-c825639514 | a6fbd7c |
| dependabot/cargo/rdkafka-0.39.0 | e76f68b |
| dependabot/cargo/reqwest-tracing-0.7.1 | e8c5dc4 |

### Advisories and alerts
| Source | Status |
|---|---|
| Repo security advisories (API) | UNKNOWN (blocked) |
| Public Security page | "There aren't any published security advisories." (web, secondary) |
| Dependabot alerts (API) | UNKNOWN (blocked) |
| Code scanning (API) | UNKNOWN (blocked) |
| Secret scanning (API) | UNKNOWN (blocked) |
| OSV scan of `Cargo.lock` (693 packages) | **FOUND**, listed below |

OSV findings (lockfile version, advisory). OSV is queried by exact version only; reachability, feature use and whether the crate is dev- or build-only were NOT verified.

| Crate | Version | Advisory | Nature |
|---|---|---|---|
| cookie | 0.16.2 | GHSA-8wcq-xq25-7fhm / RUSTSEC-2026-0594 | Private cookie nonces can repeat in processes that fork |
| h2 | 0.3.27 | RUSTSEC-2026-0258 | Unbounded empty DATA frames |
| rsa | 0.9.10 | GHSA-c38w-74pg-36hr / RUSTSEC-2023-0071 | Marvin Attack timing side channel |
| libsqlite3-sys | 0.30.1 | RUSTSEC-2026-0459 | Bundled C SQLite CVE |
| rustix | 1.1.4 | RUSTSEC-2026-0486 | xattr functions mark unwritten bytes as initialized |
| astral-tokio-tar | 0.6.2 | RUSTSEC-2026-0440 | Unmaintained |
| chrono | 0.4.45 | RUSTSEC-2026-0543 | Unmaintained |
| encoding | 0.2.33 | RUSTSEC-2021-0153 | Unmaintained |
| humantime | 2.3.0 | RUSTSEC-2026-0542 | Unmaintained |
| proc-macro-error2 | 2.0.1 | RUSTSEC-2026-0173 | Unmaintained |

### Maintenance issues (web page, secondary)
11 open per https://github.com/ianlintner/rust-oauth2-server/issues:
- [#449](https://github.com/ianlintner/rust-oauth2-server/issues/449) bug(admin): single-token Revoke silently no-ops (opened Oct 20, 2026). A functional bug with security relevance (token revocation).
- #534, #502, #485, #475, #464, #453, #440, #423, #417, #401: automated weekly docs reconciliation issues, github-actions, Sep 28 – Dec 14. Backlog of unaddressed bot issues. Example: https://github.com/ianlintner/rust-oauth2-server/issues/534
- Toolchain: `rust-version = "1.89"` (Cargo.toml). EOL status not assessed.
- Workflows present: ci, security-scan, semgrep, supply-chain-scan, scorecard and others. Their run status is UNKNOWN (not queried).
- `deny.toml` and `audit.toml` exist; their ignore lists were not reviewed.

## ianlintner/python-oauth2-server — ACTION RECOMMENDED

### Open dependency/security PRs — UNKNOWN
- API: blocked.
- Web page https://github.com/ianlintner/python-oauth2-server/pulls reportedly showed "Open 0 (0)" (secondary).
- Remote `dependabot/*` branches exist (12). A PR number, status and CI state cannot be derived from these:

| Branch | Head SHA |
|---|---|
| github_actions/github-actions-c14a7108fa | ec82ce5 |
| github_actions/pnpm/action-setup-6 | 3deda9f |
| uv/fastapi-0.162.2 | 72308f4 |
| uv/pydantic-2.14.3 | 1dcecc0 |
| uv/pydantic-settings-2.16.0 | 68a7d89 |
| uv/pydantic-settings-2.16.2 | 03f439a |
| uv/pytest-9.2.0 | 4d92d74 |
| uv/pytest-asyncio-1.4.1 | 5806a92 |
| uv/python-minor-patch-07184e1e76 | bbd70e1 |
| uv/ruff-0.17.2 | 073996a |
| uv/ruff-0.17.3 | d9c1138 |
| uv/ruff-0.17.4 | c00f712 |

Main's latest commit is "chore(deps): bump the python-minor-patch group with 7 updates (#152)". Several branches (e.g. ruff 0.17.2/.3/.4, pydantic-settings 0.16.0/.2) look superseded. This is an inference from the branch names only.

### Advisories and alerts
| Source | Status |
|---|---|
| Repo security advisories (API) | UNKNOWN (blocked) |
| Public Security page | "There aren't any published security advisories." and "No security policy detected" (web, secondary) |
| Dependabot alerts (API) | UNKNOWN (blocked) |
| Code scanning (API) | UNKNOWN (blocked) |
| Secret scanning (API) | UNKNOWN (blocked) |
| OSV scan of `uv.lock` (74 packages) | **FOUND**, listed below |

| Package | Version | Advisories |
|---|---|---|
| orjson | 3.13.0 | PYSEC-2026-4403 (hash-collision key substitution in loads), PYSEC-2026-4404 (heap overflow in dumps), PYSEC-2026-4405 (use-after-free in loads of released memoryview), PYSEC-2026-4406 (heap overflow in dumps closing nested arrays) |

Fixed versions were not retrieved, so they are UNKNOWN. Whether orjson is a direct dependency or only a transitive one was not checked.

### Maintenance issues (web page, secondary)
- 0 open issues per https://github.com/ianlintner/python-oauth2-server/issues ("Open 0 (0)").
- Runtime: `requires-python >=3.12`; Dockerfile `python:3.12-slim` (digest pinned). EOL not assessed.
- No SECURITY.md detected (per the Security page).
- Workflows present: ci, release-pr, release, scorecard, security. Run status UNKNOWN.

## Recommendations (recommendations only; none were acted on)
1. **python: assess and bump `orjson` past 3.13.0.** Evidence: four PYSEC advisories on 3.13.0 from the OSV scan of `uv.lock`. Memory-safety bugs in a JSON parser and serializer are relevant to an auth server. Confidence: medium. The scan is real, but fixed version and exposure are UNKNOWN.
2. **rust: review `rsa` 0.9.10 (Marvin), `h2` 0.3.27 and `cookie` 0.16.2.** Evidence: OSV findings above. First check whether they are reachable and whether upgrades exist; `rsa` has historically had no patched release. Confidence: medium.
3. **rust: triage #449 (revoke no-op).** Evidence: issue #449. Confidence: high that it deserves attention, since revocation failures weaken security.
4. **Reconcile the Dependabot branch/PR discrepancy.** If the PRs are really closed, delete stale `dependabot/*` branches. If they are open, merge or close them, with minor/patch groups first and CI-green ones first. Confidence: low, because the PR state is UNKNOWN.
5. **Enable or confirm Dependabot alerts, code scanning and secret scanning** (and add a SECURITY.md to the python repo), then re-run this triage with a token that can read them. Confidence: high that the visibility gap exists. Whether they are already enabled is UNKNOWN.
6. **rust: close or auto-close stale weekly docs-reconciliation issues** (#401–#534) to reduce noise that could hide real issues. Confidence: medium.
7. **rust: review the unmaintained crates** (`chrono`, `humantime`, `encoding`, `proc-macro-error2`, `astral-tokio-tar`). Low urgency. Confidence: low–medium.

## Access gaps
Both repos were added to the session read-only via `add_repo`. The git proxy allowed anonymous clones, but the GitHub API stayed blocked. The same body was returned for `pulls`, `issues`, `dependabot/alerts`, `security-advisories` and `code-scanning/alerts`, on both repos:

```
HTTP 403
{"message":"GitHub access to this repository is not enabled for this session. If this session has an add_repo tool (it may be a deferred tool that has to be loaded first), use it to request access to the repository you need, then retry. If add_repo answers that read access is already available and you need GitHub API or write access, call add_repo again with access:\"push\" to attach the repository with credentials. ...","documentation_url":"https://docs.anthropic.com/en/docs/claude-code/github-actions"}
```
(The message is truncated at "..." here for length; the rest repeated the same guidance.) I did not request push access, because the task requires strictly read-only handling of those repos.

`secret-scanning/alerts` on both repos:

```
HTTP 403
{"message":"Access to this GitHub API path is not permitted through this proxy.","documentation_url":"https://docs.anthropic.com/en/docs/claude-code/github-actions"}
```

Other limits:
- PR, issue and Security pages were read through a summarizing fetch tool, so counts and tables are secondary evidence.
- CI/check status and mergeability of PRs: UNKNOWN.
- OSV (https://api.osv.dev) was queried per package at its exact lockfile version, HTTP 200. Only lock entries with a registry `source` were queried.
