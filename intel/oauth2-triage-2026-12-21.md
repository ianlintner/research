# OAuth2 maintenance triage — 2026-12-21

Read-only shadow pilot. Targets: `ianlintner/rust-oauth2-server`, `ianlintner/python-oauth2-server`.

## Summary
- **rust-oauth2-server: UNKNOWN (partial evidence).** All GitHub API data (PRs, issues, advisories, Dependabot, code scanning, secret scanning) was blocked. Lockfile check shows 2 advisories (RUSTSEC-2026-0486 rustix, RUSTSEC-2026-0542 humantime) with no ignore entry in `deny.toml` or `audit.toml`. Recommend ACTION on those once PR/CI state can be seen.
- **python-oauth2-server: UNKNOWN (partial evidence).** All GitHub API data was blocked. `uv.lock` (73 packages) has no OSV advisories as of today.
- The session has anonymous read-only git access to both repos (shallow clone), but no GitHub API access. Attaching the repos with API credentials would have needed push-level attachment, which is outside this read-only pilot, so I did not do it.
- Open dependency/security PRs, issues, Dependabot alerts, code-scanning and secret-scanning alerts: **UNKNOWN for both repos.** None of this is reported as clear.
- Rust `Cargo.lock` (676 registry crates) vs OSV: 10 crates with advisories. 8 have documented ignores (`deny.toml` / `audit.toml`); 2 do not (below).
- Rust advisories with fixes available: rustix 1.1.4 (fixed in 1.1.6), cookie 0.16.2 (ignored, pinned by actix-web 4.x), h2 0.3.27 (ignored; patched in 0.4.16, needs actix-http change).
- Both Dockerfiles pin base images by digest (`rust:slim`, `python:3.12-slim`). Runtime EOL was not assessed beyond that.

## rust-oauth2-server
Default branch HEAD (shallow clone): `c5336b4c55f3a743239d56cc70e3c2f66061acd0` (2026-12-19). Status: **UNKNOWN**.

### Open dependency/security PRs
**UNKNOWN.** The API listing was blocked (see Access gaps). `.github/dependabot.yml` configures weekly cargo updates, so Dependabot PRs probably exist. Their existence and state are not verified.

### Advisories and alerts
| Source | Status |
|---|---|
| Repository security advisories | UNKNOWN (403) |
| Dependabot alerts | UNKNOWN (403) |
| Code scanning | UNKNOWN (403) |
| Secret scanning | UNKNOWN (403, proxy path blocked) |
| OSV query of `Cargo.lock` (676 crates.io packages; `POST https://api.osv.dev/v1/querybatch` returned 200) | FOUND: 10 crates, below |

Crates are matched by exact locked version. Ignore status comes from `deny.toml` / `audit.toml` on the default branch.

| Crate / version | Advisory | Nature | Fixed in | Ignored in repo? |
|---|---|---|---|---|
| rustix 1.1.4 | [RUSTSEC-2026-0486](https://rustsec.org/advisories/RUSTSEC-2026-0486) | xattr zero-length buffer marks bytes initialized | 1.1.6 | **No ignore found** |
| humantime 2.3.0 | [RUSTSEC-2026-0542](https://rustsec.org/advisories/RUSTSEC-2026-0542) | unmaintained | none | **No ignore found** |
| h2 0.3.27 | [RUSTSEC-2026-0258](https://rustsec.org/advisories/RUSTSEC-2026-0258) | unbounded empty DATA frames | 0.4.16 | Yes: transitive via actix-http, reviewed 2026-09-21 |
| cookie 0.16.2 | [RUSTSEC-2026-0594](https://rustsec.org/advisories/RUSTSEC-2026-0594) / GHSA-8wcq-xq25-7fhm | private cookie nonces may repeat after fork | 0.18.3 | Yes: re-review 2027-02-26 |
| libsqlite3-sys 0.30.1 | [RUSTSEC-2026-0459](https://rustsec.org/advisories/RUSTSEC-2026-0459) | bundled SQLite CVE | 0.39.0 | Yes: pinned by sqlx-sqlite 0.8.6 |
| rsa 0.9.10 | [RUSTSEC-2023-0071](https://rustsec.org/advisories/RUSTSEC-2023-0071) / GHSA-c38w-74pg-36hr | Marvin timing attack | 0.10.0 | Yes: disabled sqlx-mysql only; re-evaluate 2027-06-30 |
| chrono 0.4.45 | [RUSTSEC-2026-0543](https://rustsec.org/advisories/RUSTSEC-2026-0543) | unmaintained | none | Yes |
| astral-tokio-tar 0.6.2 | [RUSTSEC-2026-0440](https://rustsec.org/advisories/RUSTSEC-2026-0440) | unmaintained (dev-only) | none | Yes |
| proc-macro-error2 2.0.1 | [RUSTSEC-2026-0173](https://rustsec.org/advisories/RUSTSEC-2026-0173) | unmaintained | none | Yes |
| encoding 0.2.33 | [RUSTSEC-2021-0153](https://rustsec.org/advisories/RUSTSEC-2021-0153) | unmaintained | none | Yes |

Caveats: my grep for ignore entries was simple. A different config file or a CI-level ignore could cover the two "No ignore found" rows. Whether the repo's `security-scan.yml` currently fails was not checked.

### Maintenance issues
**UNKNOWN.** Issue listing blocked. Workflow files present: ci, e2e-kind(-extended), nightly-coverage, release(-pr), scorecard, security-scan, semgrep, supply-chain-scan, weekly-benchmarks, weekly-docs-reconciliation. Run status was not inspected, so stale or failing workflows are UNKNOWN. `rust-version = "1.89"` is the workspace MSRV; EOL status not assessed.

## python-oauth2-server
Default branch HEAD (shallow clone): `4fa7078a598f791e3acd9d00a15af053c8e3eaef` (2026-12-20). Status: **UNKNOWN**.

### Open dependency/security PRs
**UNKNOWN** (API blocked). `.github/dependabot.yml` exists.

### Advisories and alerts
| Source | Status |
|---|---|
| Repository security advisories | UNKNOWN (403) |
| Dependabot alerts | UNKNOWN (403) |
| Code scanning | UNKNOWN (403) |
| Secret scanning | UNKNOWN (403, proxy path blocked) |
| OSV query of `uv.lock` (73 PyPI packages; `POST https://api.osv.dev/v1/querybatch`, 200) | NONE (verified): no package returned vulnerabilities |

The OSV result covers only versions pinned in `uv.lock`. It does not cover Dependabot alert state, base-image CVEs, or anything not in the lockfile. `pyproject.toml` uses `>=` lower bounds with `requires-python >=3.12`.

### Maintenance issues
**UNKNOWN** (API blocked). Workflows present: ci, release-pr, release, scorecard, security. Run status was not inspected.

## Recommendations (prioritized; none acted on)
1. **Rust: decide on rustix RUSTSEC-2026-0486 and humantime RUSTSEC-2026-0542.** Run `cargo update -p rustix` to reach >=1.1.6. For humantime, either add a reviewed ignore or replace it. Evidence: the two rows above, with no ignore entries found. Confidence: medium. Verify with `cargo deny check` / `cargo audit` first, since a hidden ignore or a newer lock on a PR branch may already cover them.
2. **Grant API read access for the next run.** Without it every PR, issue, alert and CI status stays UNKNOWN. Confidence: high. Evidence: Access gaps below.
3. **Rust: revisit ignore expirations.** Re-review cookie 0.16.2 (2027-02-26), the rsa residual (2027-06-30), and h2 0.3 (check whether actix-http has moved to h2 >=0.4.16). Confidence: medium.
4. **Both repos: confirm "Dependabot security updates" and alerts are enabled in repo settings.** The Rust `dependabot.yml` itself says this setting is required for security PRs. State is UNKNOWN to me. Confidence: low-medium.
5. **Python: no lockfile advisories found today.** Keep Dependabot's cadence. Re-run this triage with API access to see pending PRs. Confidence: medium.

## Access gaps
Both repos returned the same body on the first 7 endpoints each:

```
HTTP/1.1 403 Forbidden
{"message":"GitHub access to this repository is not enabled for this session. If this is the new name of a repository that this session has, use the old name. For any other repository: If this session has an add_repo tool (it may be a deferred tool that has to be loaded first), use it to request access to the repository you need, then retry. If add_repo answers that read access is already available and you need GitHub API or write access, call add_repo again with access:"push" to attach the repositor
```
(The response body was cut off at 600 characters in my capture; the rest is not recorded.)

Endpoints affected (per repo, `repos/ianlintner/{repo}/`): `pulls?state=open`, `issues?state=open`, `security-advisories`, `dependabot/alerts`, `code-scanning/alerts`, `contents/Cargo.toml`, `contents/pyproject.toml`.
`contents/*` was blocked for both repos; manifests were read from the shallow git clones instead.

Secret scanning (`secret-scanning/alerts`, both repos):

```
HTTP/1.1 403 Forbidden
{"message":"Access to this GitHub API path is not permitted through this proxy.","documentation_url":"https://docs.anthropic.com/en/docs/claude-code/github-actions"}
```

Public web pages (`https://github.com/ianlintner/{rust,python}-oauth2-server/{pulls,issues}`): curl returned HTTP `403` for all four (body not captured).

Not queried: PyPI advisory DB and RustSec directly (OSV was used as an aggregator). No instructions were found inside fetched content.
