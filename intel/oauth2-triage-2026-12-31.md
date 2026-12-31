# OAuth2 maintenance triage — 2026-12-31

Read-only shadow pilot. Repos: [rust-oauth2-server](https://github.com/ianlintner/rust-oauth2-server), [python-oauth2-server](https://github.com/ianlintner/python-oauth2-server).

## Summary
- **Overall: the GitHub API was blocked for both repos, so PRs, issues, Dependabot alerts, code-scanning and repo security advisories are all UNKNOWN.** Details are under "Access gaps".
- **rust-oauth2-server: UNKNOWN** (API areas) and **ACTION RECOMMENDED** (lockfile). OSV.dev matched 11 advisories against `Cargo.lock` at `164aa5d`. Of these, 3 are not named in any ignore file I found: `GHSA-8wcq-xq25-7fhm`, `RUSTSEC-2026-0542` and `GHSA-c38w-74pg-36hr`.
- **python-oauth2-server: UNKNOWN** (API areas). The OSV lockfile scan of `uv.lock` at `0f60f3d` returned no matches (NONE, verified), but that is not a full clear because the API areas are UNKNOWN.
- Both repos' `.github/dependabot.yml` files exist, so Dependabot version updates are configured. Whether Dependabot security updates and alerts are enabled is UNKNOWN.
- Nothing in either repo was modified. The only write is this file, on a claude/ branch.

## Method
- Shallow `git clone` of both repos, served by the session's anonymous read proxy, then manifests and lockfiles read locally.
- Lockfile packages queried against the OSV.dev batch API (`POST https://api.osv.dev/v1/querybatch`, 2xx). The Rust query covered 676 registry crates and the Python query 72 registry packages.
- OSV is the only advisory source used. GHSA and RustSec appear through OSV, but PyPI Advisory DB coverage was not checked separately.
- OSV was queried on exact versions only; this is not a reachability analysis.

## ianlintner/rust-oauth2-server — OVERALL: ACTION RECOMMENDED + UNKNOWN areas
Default-branch head at clone time: `164aa5d865ca1ee548d162a26c704ed96454410e` (2026-12-29). Declared MSRV is 1.89 (`Cargo.toml` `rust-version`). EOL status of that toolchain is UNKNOWN (not checked).

### Open dependency/security PRs — UNKNOWN
See Access gaps (API calls 1 and 2). Number, title, age and CI status could not be listed.

### Advisories and alerts
| Source | Status |
|---|---|
| Repository security advisories | UNKNOWN |
| Dependabot alerts | UNKNOWN |
| Code-scanning alerts | UNKNOWN |
| Secret-scanning alerts | UNKNOWN |
| Lockfile vs OSV (`Cargo.lock`, `POST /v1/querybatch`, 2xx) | **FOUND** (11, below) |

Ignore status comes from `grep` of `deny.toml`, `audit.toml` and `.cargo/audit.toml` for the ID. A match means the ID is mentioned, not that the ignore is correct or unexpired.

| Crate / version | Advisory | Summary | Fixed in (per OSV) | Named in ignore files? |
|---|---|---|---|---|
| astral-tokio-tar 0.6.2 | [RUSTSEC-2026-0440](https://osv.dev/vulnerability/RUSTSEC-2026-0440) | unmaintained | none | yes (all 3) |
| chrono 0.4.45 | [RUSTSEC-2026-0543](https://osv.dev/vulnerability/RUSTSEC-2026-0543) | unmaintained | none | yes (all 3) |
| cookie 0.16.2 | [GHSA-8wcq-xq25-7fhm](https://osv.dev/vulnerability/GHSA-8wcq-xq25-7fhm) | private cookie nonces can repeat in processes that fork | 0.18.3 | **no** |
| cookie 0.16.2 | [RUSTSEC-2026-0594](https://osv.dev/vulnerability/RUSTSEC-2026-0594) | same issue (RustSec ID) | 0.12.0 / 0.18.3 | yes (`deny.toml`, `.cargo/audit.toml`) |
| encoding 0.2.33 | [RUSTSEC-2021-0153](https://osv.dev/vulnerability/RUSTSEC-2021-0153) | unmaintained | none | yes (`audit.toml`, `.cargo/audit.toml`) |
| h2 0.3.27 | [RUSTSEC-2026-0258](https://osv.dev/vulnerability/RUSTSEC-2026-0258) | unbounded empty DATA frames | 0.4.16 | yes (`deny.toml`, `.cargo/audit.toml`) |
| humantime 2.3.0 | [RUSTSEC-2026-0542](https://osv.dev/vulnerability/RUSTSEC-2026-0542) | unmaintained | none | **no** |
| libsqlite3-sys 0.30.1 | [RUSTSEC-2026-0459](https://osv.dev/vulnerability/RUSTSEC-2026-0459) | bundled SQLite CVE | 0.39.0 | yes (all 3) |
| proc-macro-error2 2.0.1 | [RUSTSEC-2026-0173](https://osv.dev/vulnerability/RUSTSEC-2026-0173) | unmaintained | none | yes (`deny.toml`, `audit.toml`) |
| rsa 0.9.10 | [GHSA-c38w-74pg-36hr](https://osv.dev/vulnerability/GHSA-c38w-74pg-36hr) | Marvin timing attack | 0.10.0 | **no** (GHSA alias of RUSTSEC-2023-0071, which is ignored) |
| rsa 0.9.10 | [RUSTSEC-2023-0071](https://osv.dev/vulnerability/RUSTSEC-2023-0071) | Marvin timing attack | 0.10.0 | yes (all 3) |

Notes:
- `audit.toml` comments say the residual `rsa 0.9.10` comes only from the disabled optional `sqlx-mysql` driver, with a review date of 2027-06-30. I did not verify that claim.
- `h2 0.3.27` is on a different release line from OSV's listed fix (0.4.16). Whether 0.3.x is affected is UNKNOWN. Its ignore entry was not reviewed.
- Dependabot config comments reference deferred bumps (opentelemetry 0.33, httpmock 0.9, an actix-http override). These are the repo's own text, read as data.

### Maintenance issues — UNKNOWN
See Access gaps (API call 2). Workflow files present in `.github/workflows`: ci, e2e-kind(-extended), nightly-coverage, release-pr, release, reusable-kind-e2e, scorecard, security-scan, semgrep, supply-chain-scan, weekly-benchmarks, weekly-docs-reconciliation. Run status of these workflows is UNKNOWN.

## ianlintner/python-oauth2-server — OVERALL: UNKNOWN
Default-branch head at clone time: `0f60f3d51423e27cd7c3a712ca92535528d35479` (2026-12-31). Requires Python >=3.12, with CI and Dockerfile on 3.12.

### Open dependency/security PRs — UNKNOWN
See Access gaps. `.github/dependabot.yml` configures weekly `uv` and `github-actions` updates with a 7-day cooldown and a limit of 5 open PRs each. Its comment mentions an automated "approved-PR sweep" that merges patch/minor Dependabot PRs. The comment was read as data and not acted on.

### Advisories and alerts
| Source | Status |
|---|---|
| Repository security advisories | UNKNOWN |
| Dependabot alerts | UNKNOWN |
| Code-scanning alerts | UNKNOWN |
| Secret-scanning alerts | UNKNOWN |
| Lockfile vs OSV (`uv.lock`, `POST /v1/querybatch`, 2xx) | NONE (verified, 72 registry packages, empty result) |

`pyproject.toml` dependency ranges were not separately resolved. Only the `uv.lock` pins were checked.

### Maintenance issues — UNKNOWN
Workflows present: ci, release-pr, release, scorecard, security. Run status is UNKNOWN.

## Recommendations (recommendations only; nothing was acted on)
1. **Rust: decide on `GHSA-8wcq-xq25-7fhm` (cookie 0.16.2, fix 0.18.3).** Confirm whether `cookie 0.16.2` is reachable and whether the RUSTSEC-2026-0594 ignore also covers this GHSA ID. Add the alias to the ignore files, or upgrade. Evidence: OSV table above. Confidence: medium.
2. **Rust: add `RUSTSEC-2026-0542` (humantime, unmaintained, no fix) to the ignore or triage files, or replace the crate.** It is the only unmaintained-crate hit not named in any ignore file. Confidence: medium.
3. **Rust: add `GHSA-c38w-74pg-36hr` as an alias of the existing RUSTSEC-2023-0071 ignore, if the tooling reports GHSA IDs.** Confidence: low-medium.
4. **Rust: re-review `h2 0.3.27` (RUSTSEC-2026-0258) and `libsqlite3-sys 0.30.1` (RUSTSEC-2026-0459, fix 0.39.0).** These two are real vulnerabilities with fixed versions, not unmaintained notices, and both are currently ignored. Confidence: medium.
5. **Both: restore API access, or have the owner check the following.** Settings -> Code security should show Dependabot alerts and security updates enabled, and the open PR list, issue list and Dependabot alert list should be reviewed manually. Until then, PR and alert status is UNKNOWN. Confidence: high.
6. **Python: no lockfile action indicated by OSV.** Revisit once the API areas are readable. Confidence: medium.

## Access gaps
Every `gh api repos/ianlintner/{rust,python}-oauth2-server/...` call below failed identically for both repos. The endpoints were `pulls?state=open`, `issues?state=open`, `security-advisories`, `dependabot/alerts` and `code-scanning/alerts`. `gh` printed an HTTP 403 for them. The verbatim body for all five:

```
HTTP 403
{"message":"GitHub access to this repository is not enabled for this session. If this is the new name of a repository that this session has, use the old name. For any other repository: If this session has an add_repo tool (it may be a deferred tool that has to be loaded first), use it to request access to the repository you need, then retry. If add_repo answers that read access is already available and you need GitHub API or write access, call add_repo again with access:\"push\" to attach the repository with credentials. If this session has no add_repo tool, it cannot add a repository itself: use another way your instructions give to reach the repository if there is one, and otherwise say so in your answer and go on with whatever does not need it.","documentation_url":"https://docs.anthropic.com/en/docs/claude-code/github-actions"}
```

`secret-scanning/alerts` for both repos:

```
HTTP 403
{"message":"Access to this GitHub API path is not permitted through this proxy.","documentation_url":"https://docs.anthropic.com/en/docs/claude-code/github-actions"}
```

Also: `add_repo` (read) reported "read_available" for git clone only and said GitHub API tools do not cover unattached repos. I did not request `access:"push"`, because that is outside this read-only pilot. The GitHub MCP server also failed to connect: `Dynamic Client Registration rejected (HTTP 403): { message : This GitHub API path is not available: sessions are bound to their configured repositories...` (truncated in the harness). The WebSearch and WebFetch public-page route was not attempted.
