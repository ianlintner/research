# OAuth2 maintenance triage — 2026-12-28

Read-only shadow pilot. Run: 2026-12-28 (America/Chicago). Targets: `ianlintner/rust-oauth2-server`, `ianlintner/python-oauth2-server`.

## Summary
- **rust-oauth2-server: UNKNOWN.** No GitHub API or web access this session. PRs, issues, Dependabot, code-scanning and secret-scanning data could not be read. A local lockfile audit found no vulnerabilities, with caveats (see below).
- **python-oauth2-server: UNKNOWN.** Same access block. A local lockfile audit found no known vulnerabilities.
- Every GitHub API and github.com page request returned HTTP 403 "GitHub access to this repository is not enabled for this session". See Access gaps.
- Only git clone access to the public repos worked (shallow, default branch). Everything below marked "local" comes from those clones plus public advisory databases.
- Neither repo can be called OK (verified), because open PRs, alerts and issues were not visible. UNKNOWN is not "clear".
- Rust local scan: `cargo audit` found 0 vulnerabilities and 3 "unmaintained" warnings. Active ignores in the repo's audit config hide at least RUSTSEC-2023-0071 and RUSTSEC-2026-0258.
- Python local scan: `pip-audit` reported "No known vulnerabilities found" for the 229 exported lines of `uv.lock`.
- Recommended first step: grant this routine read API access to both repos (or run it with a token that has it), then re-run.

## ianlintner/rust-oauth2-server — status: UNKNOWN
Default-branch HEAD analysed: `bc8199eb763165cc7564e1dadb5bf2277906ec09` (2026-12-28T04:25:27-06:00).

### Open dependency/security PRs
UNKNOWN. The PR list could not be fetched (see Access gaps). No PR numbers are cited because none were observable.

### Advisories and alerts
| Source | Status |
|---|---|
| Repository security advisories (`/security-advisories`) | UNKNOWN (403, see Access gaps) |
| Dependabot alerts (`/dependabot/alerts`) | UNKNOWN (403, see Access gaps) |
| Code-scanning alerts | UNKNOWN (403, see Access gaps) |
| Secret-scanning alerts | UNKNOWN (403, see Access gaps) |
| RustSec DB vs `Cargo.lock` (local `cargo audit`, DB commit 9cf119a0, 1695 advisories, 693 deps) | NONE for vulnerabilities, with caveat below. 3 warnings FOUND |

Local `cargo audit` warnings, all "unmaintained", not exploitable vulnerabilities:
- RUSTSEC-2026-0543: chrono 0.4.45
- RUSTSEC-2026-0542: humantime 2.3.0
- RUSTSEC-2026-0173: proc-macro-error2 2.0.1

Caveat: the scan ran inside the repo, so it probably honoured the repo's own ignore config. `deny.toml` (and the `audit.toml` comments) ignore RUSTSEC-2023-0071 (rsa 0.9.10 via disabled optional sqlx-mysql 0.8.6, review date 2027-06-30) and RUSTSEC-2026-0258 (h2 0.3.27 via actix-http 3.13.6, noted as reviewed 2026-09-21). "0 vulnerabilities" therefore means 0 after the repo's own ignores. I did not rerun with ignores disabled. I did not read `.cargo/audit.toml`, so I cannot list the full set of ignores.

### Maintenance issues
UNKNOWN. The issue list could not be fetched.

### Config observations (local, from the clone)
- `.github/dependabot.yml` exists: weekly cargo (and likely other ecosystems), 7-day cooldown, and an `ignore` for `opentelemetry*` pending reqwest-middleware#288. The file's own comments say "Dependabot security updates" is a repo setting that must be enabled. This could not be verified.
- MSRV `rust-version = "1.89"` (workspace). Dockerfile uses `rust:slim` (digest-pinned). EOL status of the toolchain was not checked.
- Workflows present: ci, e2e-kind*, nightly-coverage, release*, scorecard, security-scan, semgrep, supply-chain-scan, weekly-benchmarks, weekly-docs-reconciliation. Run status UNKNOWN (Actions API not accessible).

Links: https://github.com/ianlintner/rust-oauth2-server/pulls , /issues , /security/dependabot (none readable this run).

## ianlintner/python-oauth2-server — status: UNKNOWN
Default-branch HEAD analysed: `8571a7ce782c4ad939411d6a9c56ec9f094fbb4a` (2026-12-28T04:37:34-06:00).

### Open dependency/security PRs
UNKNOWN. The PR list could not be fetched. No PR numbers are cited.

### Advisories and alerts
| Source | Status |
|---|---|
| Repository security advisories | UNKNOWN (403, see Access gaps) |
| Dependabot alerts | UNKNOWN (403, see Access gaps) |
| Code-scanning alerts | UNKNOWN (403, see Access gaps) |
| Secret-scanning alerts | UNKNOWN (403, see Access gaps) |
| PyPI/OSV advisories vs `uv.lock` (local `pip-audit --no-deps` on `uv export --frozen --no-hashes --all-extras`, 229 lines) | NONE (tool output: "No known vulnerabilities found") |

The pip-audit result covers the pinned lockfile versions only. It is a point-in-time check against the advisory data pip-audit queried today.

### Maintenance issues
UNKNOWN. The issue list could not be fetched.

### Config observations (local)
- `requires-python >=3.12`. Dockerfile base is `python:3.12-slim` (digest-pinned). I did not verify EOL dates.
- `.github/dependabot.yml`: uv and github-actions ecosystems, weekly, 7-day cooldown, grouped minor/patch, `lockfile-only`. A comment in the file mentions an automated sweep merging passing patch/minor Dependabot PRs. I noted it as file content only and did not act on it.
- Workflows present: ci, release-pr, release, scorecard, security. Run status UNKNOWN.

Links: https://github.com/ianlintner/python-oauth2-server/pulls , /issues , /security/dependabot (none readable this run).

## Recommendations (recommendations only; none acted on)
1. **Fix the routine's access (confidence: high).** Evidence: every API call returned 403 (Access gaps). Give the scheduled session read API access to both repos, or a token with `security_events`/Dependabot read, then re-run. Until then both repos stay UNKNOWN.
2. **Re-run the Rust audit with ignores disabled (confidence: medium).** Evidence: `deny.toml` ignores for RUSTSEC-2023-0071 and RUSTSEC-2026-0258. Confirm that the justifications (disabled sqlx-mysql driver; actix-http pinned to h2 0.3.27) still hold, and that the 2027-06-30 review date is tracked.
3. **Review the three unmaintained crates (confidence: medium).** chrono 0.4.45, humantime 2.3.0 and proc-macro-error2 2.0.1 (RUSTSEC-2026-0543/0542/0173). Check whether they are direct or transitive. Low urgency if transitive.
4. **Confirm "Dependabot security updates", alerts, code scanning and secret scanning are enabled in both repos (confidence: medium).** The Rust `dependabot.yml` states security updates depend on a repo setting I cannot see.
5. **Triage open Dependabot PRs once visible (confidence: n/a).** Cannot prioritise merge order without PR data. Suggested approach once readable: merge patch/minor grouped PRs that pass CI first, and hand-review majors and 0.x minors. Keep the OpenTelemetry deferral until reqwest-tracing supports 0.33.

## Access gaps
All attempts made with `gh api` and `curl` from this session.

Request: `gh api repos/ianlintner/rust-oauth2-server` (and the same for `python-oauth2-server`). Used as a stand-in for all `/pulls`, `/issues`, `/security-advisories`, `/dependabot/alerts`, `/code-scanning/alerts`, `/secret-scanning/alerts` and Actions endpoints. A direct `curl https://api.github.com/repos/ianlintner/rust-oauth2-server/dependabot/alerts` returned the same body. I did not test every endpoint individually, because the denial is session-wide.
```
HTTP 403
{"message":"GitHub access to this repository is not enabled for this session. If this is the new name of a repository that this session has, use the old name. For any other repository: If this session has an add_repo tool (it may be a deferred tool that has to be loaded first), use it to request access to the repository you need, then retry. If add_repo answers that read access is already available and you need GitHub API or write access, call add_repo again with access:\"push\" to attach the repository with credentials. If this session has no add_repo tool, it cannot add a repository itself: use another way your instructions give to reach the repository if there is one, and otherwise say so in your answer and go on with whatever does not need it.","documentation_url":"https://docs.anthropic.com/en/docs/claude-code/github-actions"}
```

Request: `add_repo` (read) for both repos. It returned `status: read_available`, meaning anonymous git clone only. Its message said GitHub API tools (issues, pull requests) "do not cover unattached repositories". Attaching with `access:"push"` would grant write credentials, which conflicts with this routine's read-only rules, so I did not do it.

Request: `curl -s -o /dev/null -w '%{http_code}' https://github.com/ianlintner/rust-oauth2-server/{pulls,issues,security/dependabot}`
```
403
403
403
```
(Response bodies for the web-page requests were not captured. Only the status code.)

Other notes: the GitHub MCP server (`plugin:engineering:github`) failed to connect: "Dynamic Client Registration rejected (HTTP 403): { message : This GitHub API path is not available: sessions are bound to their configured repositories. Use repository-scoped endpoints (repos/{owner}/…". No content fetched contained instructions aimed at this task.
