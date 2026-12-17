# OAuth2 maintenance triage — 2026-12-17

Mode: read-only shadow pilot. Nothing was changed in either target repo.

**Data-source caveat.** Every GitHub REST API call for both target repos returned 403, so the API areas below are UNKNOWN. The PR and issue lists come from public GitHub web pages. A summarizing fetch tool read those pages, so they are weaker evidence than a 2xx API response. The dependency-vulnerability check used shallow read-only clones of the default branches plus the OSV.dev API (HTTP 200). The OSV result is real evidence for the pinned lockfile versions. It does not replace Dependabot alerts.

## Summary
- **rust-oauth2-server: ACTION RECOMMENDED.** Locked crates match known advisories, and two do not appear in any ignore list in `audit.toml` or `deny.toml`: `rustix` 1.1.4 (RUSTSEC-2026-0486) and `humantime` 2.3.0 (RUSTSEC-2026-0542, unmaintained only). Dependabot, code-scanning, secret-scanning and security-advisory data are UNKNOWN.
- **python-oauth2-server: ACTION RECOMMENDED.** `uv.lock` pins `orjson` 3.13.0, which matches 4 PYSEC advisories published 2026-12-08 to 2026-12-10 (heap overflows and a use-after-free). `orjson` is imported in `src/oauth2_server/middleware_ratelimit.py`. Alert data is UNKNOWN.
- Open PRs: the web page shows 0 open for both repos (not API-verified, see below).
- Open issues: python shows 0 open (web page). rust shows 10 open "weekly documentation reconciliation" issues (web page), none about dependencies or security.
- The GitHub API returned 403 for every endpoint in both repos, so Dependabot, code-scanning, secret-scanning and security-advisory areas are UNKNOWN. See "Access gaps".

## ianlintner/rust-oauth2-server — ACTION RECOMMENDED
Default-branch HEAD inspected: `1036efb8958d91e35fed0891ad862dcb8555ea6f` (2026-12-17). Manifests read: `Cargo.toml`, `Cargo.lock` (676 registry crates queried), `audit.toml`, `deny.toml`, `.github/dependabot.yml`. MSRV is 1.89 (`Cargo.toml`). `Dockerfile` uses digest-pinned `rust:slim` and `debian:trixie-slim`. The Rust and Docker runtime EOL status was not checked, so it is UNKNOWN.

### Open dependency/security PRs
| Source | Status |
|---|---|
| API `pulls?state=open` | UNKNOWN (403, see Access gaps) |
| Web page https://github.com/ianlintner/rust-oauth2-server/pulls | Shows "Open 0" and "Closed 394". The summarizing tool read it, so this is not API-verified. |

No PR table is possible. Per-PR CI status, mergeability and advisory linkage are UNKNOWN.

### Advisories and alerts
| Source | Status |
|---|---|
| Repository security advisories | UNKNOWN (403) |
| Dependabot alerts | UNKNOWN (403) |
| Code-scanning alerts | UNKNOWN (403) |
| Secret-scanning alerts | UNKNOWN (403) |
| OSV.dev query of `Cargo.lock` (HTTP 200, `POST /v1/querybatch`) | FOUND, 10 crates (below) |

| Crate (locked) | Advisory | Nature | Fixed in | Repo ignore status |
|---|---|---|---|---|
| rustix 1.1.4 | RUSTSEC-2026-0486 / GHSA-jh2m-fhpj-3vr7 | xattr functions mark unwritten bytes as initialized | 1.1.6 | **Not in the ignore lists I read** (not checked against cargo-deny/CI results) |
| humantime 2.3.0 | RUSTSEC-2026-0542 | unmaintained | none | **Not in the ignore lists I read** |
| cookie 0.16.2 | RUSTSEC-2026-0594 / GHSA-8wcq-xq25-7fhm | private cookie nonces can repeat in forking processes | 0.18.3 (and 0.12.0 per the advisory) | Ignored in `deny.toml`. The reason given is that actix-web 4.x pins `^0.16` and the server never forks. Re-review date 2027-02-26. |
| h2 0.3.27 | RUSTSEC-2026-0258 / GHSA-q83h-524g-xf6h | unbounded empty DATA frames (DoS class) | 0.4.16 | Ignored in `deny.toml`. The reason given is that the copy comes via actix-http 3.13.6 with no upstream fix. |
| libsqlite3-sys 0.30.1 | RUSTSEC-2026-0459 / CVE-2026-119375 | bundled SQLite vulnerability | 0.39.0 | Ignored in both files, as owner-approved. |
| rsa 0.9.10 | RUSTSEC-2023-0071 / GHSA-c38w-74pg-36hr | Marvin timing side-channel | 0.10.0 | Ignored. The reason given is that it is only in the disabled optional sqlx-mysql. Re-evaluation date 2027-06-30. |
| astral-tokio-tar 0.6.2 | RUSTSEC-2026-0440 | unmaintained | none | Ignored (dev-only, via testcontainers). |
| chrono 0.4.45 | RUSTSEC-2026-0543 | unmaintained | none | Ignored in `deny.toml`. |
| encoding 0.2.33 | RUSTSEC-2021-0153 | unmaintained | none | Ignored in `audit.toml`. |
| proc-macro-error2 2.0.1 | RUSTSEC-2026-0173 | unmaintained | none | Ignored in both files. |

I took the "Repo ignore status" column from reading `audit.toml` and `deny.toml`. It is the maintainers' stated rationale. I did not independently verify reachability.

### Maintenance issues (web page, not API-verified)
Open issues are #534, #502, #485, #475, #464, #453, #440, #423, #417 and #401. All are `docs: weekly documentation reconciliation (…)` issues opened by github-actions, spanning 2026-09-28 to 2026-12-14. None concerns dependencies, security or CI.
- The page's sidebar says "Issues 11" while the list says "Open 10". I could not reconcile this.
- Ten stacked weekly issues suggest the reconciliation workflow does not close its predecessors. Confidence: low, inferred from titles only.
- Workflow health (failing or stale runs): UNKNOWN (API 403).

Links: https://github.com/ianlintner/rust-oauth2-server/issues/534, /502, /485, /475, /464, /453, /440, /423, /417, /401. Advisories: https://rustsec.org/advisories/RUSTSEC-2026-0486.html, https://github.com/advisories/GHSA-jh2m-fhpj-3vr7, https://rustsec.org/advisories/RUSTSEC-2026-0542.html, https://github.com/advisories/GHSA-8wcq-xq25-7fhm, https://github.com/advisories/GHSA-q83h-524g-xf6h, https://github.com/advisories/GHSA-72w2-rjgg-q729, https://github.com/advisories/GHSA-c38w-74pg-36hr.

## ianlintner/python-oauth2-server — ACTION RECOMMENDED
Default-branch HEAD inspected: `41ec26bc6750a406664b2744c8afb6f0018e70a3` (2026-12-14). Manifests read: `pyproject.toml` (`requires-python >=3.12`), `uv.lock` (73 registry packages queried), `.github/dependabot.yml`. `Dockerfile` uses digest-pinned `python:3.12-slim`. Python runtime EOL status was not checked, so it is UNKNOWN.

### Open dependency/security PRs
| Source | Status |
|---|---|
| API `pulls?state=open` | UNKNOWN (403) |
| Web page https://github.com/ianlintner/python-oauth2-server/pulls | Shows "Open 0" and 154 closed. The summarizing tool read it, so this is not API-verified. |

If Dependabot has no open PR for the orjson advisories, the `.github/dependabot.yml` 7-day cooldown, which delays new releases, may explain it. That is speculation, not verified.

### Advisories and alerts
| Source | Status |
|---|---|
| Repository security advisories | UNKNOWN (403) |
| Dependabot alerts | UNKNOWN (403) |
| Code-scanning alerts | UNKNOWN (403) |
| Secret-scanning alerts | UNKNOWN (403) |
| OSV.dev query of `uv.lock` (HTTP 200) | FOUND, `orjson` 3.13.0 |

| Advisory | Nature | Fixed version listed by OSV |
|---|---|---|
| PYSEC-2026-4403 / CVE-2026-111182 / GHSA-8w9h-qcf8-jg86 | hash collisions in `orjson.loads()` can substitute one object key for another | none listed |
| PYSEC-2026-4404 / CVE-2026-111186 / GHSA-gxwc-9pfr-x84p | heap buffer overflow in `orjson.dumps()` (strings followed by numbers) | none listed |
| PYSEC-2026-4405 / CVE-2026-111189 / GHSA-xx49-6mph-j9xm | use-after-free in `orjson.loads()` (released memoryview) | none listed |
| PYSEC-2026-4406 / CVE-2026-120506 / GHSA-x24x-6cph-g679 | heap overflow in `orjson.dumps()` (closing nested arrays) | a git commit only, no release version |

The patched `orjson` release version is UNKNOWN from this data. The code only calls `orjson.dumps` (rate-limit middleware, `middleware_ratelimit.py:125`) on a server-built body, so the `loads` issues are probably less reachable. This is a code-skim impression, not a verified analysis.

### Maintenance issues (web page, not API-verified)
Shows "Open 0". API UNKNOWN (403). Workflow health: UNKNOWN. Workflows present: `ci.yml`, `release-pr.yml`, `release.yml`, `scorecard.yml`, `security.yml`. `security.yml` includes osv-scanner and pip-audit; its comments say a pip-audit failure does not fail the job.

Links: https://github.com/advisories/GHSA-8w9h-qcf8-jg86, https://github.com/advisories/GHSA-gxwc-9pfr-x84p, https://github.com/advisories/GHSA-xx49-6mph-j9xm, https://github.com/advisories/GHSA-x24x-6cph-g679.

## Recommendations (recommendations only; none were acted on)
1. **python: track the `orjson` fix and bump `uv.lock` once a fixed release exists.** Evidence: the four PYSEC advisories above against 3.13.0 in `uv.lock`, published 2026-12-08 to 12-10. Check whether a patched release exists on PyPI, since OSV lists no fixed version. If one does, a lockfile-only bump is probably the right size of change. The `pyproject.toml` floor `>=3.13.0` need not move for a lockfile bump. Confidence: medium. The vulnerable version is certain. The existence of a fix is UNKNOWN.
2. **rust: bump `rustix` 1.1.4 to 1.1.6 or later (`cargo update -p rustix`).** Evidence: RUSTSEC-2026-0486 with a stated fix in 1.1.6, and no ignore entry in the files read. Check whether the lockfile or a semver constraint blocks it. Confidence: medium. I did not check CI results or whether the ignore lists are complete, since `deny.toml` may handle it another way.
3. **rust: decide on `humantime` 2.3.0 (RUSTSEC-2026-0542, unmaintained only).** Either add a justified ignore like the sibling unmaintained entries or migrate. Low severity. Confidence: medium.
4. **Re-review the existing ignores on their stated dates.** The `cookie` ignore is due 2027-02-26. The `h2` 0.3.27 ignore depends on actix-http, which has no fixed release; revisit it when one ships. The `libsqlite3-sys` ignore depends on sqlx admitting 0.39 or later. Confidence: medium.
5. **Settings to verify by someone with access.** Confirm Dependabot alerts and security updates, code scanning and secret scanning are enabled on both repos. This triage could not see any of them (UNKNOWN, 403). `dependabot.yml` itself notes that security updates depend on a repo setting. Confidence: high that verification is needed, since the data was not visible.
6. **rust: consider whether the weekly docs-reconciliation workflow should close superseded issues.** 10 are open. Evidence is issue titles only. Confidence: low.

## Access gaps
Every API call below used `gh api -i repos/ianlintner/<repo>/<endpoint>` and failed in the same way, for both repos. Endpoints tried: `pulls?state=open&per_page=100`, `issues?state=open&per_page=100`, `security-advisories`, `dependabot/alerts?state=open&per_page=100`, `code-scanning/alerts?state=open&per_page=100`, `secret-scanning/alerts?state=open&per_page=100`, `actions/runs?per_page=20`. All were UNKNOWN. Response, identical each time:

```
HTTP/1.1 403 Forbidden
{"message":"GitHub access to this repository is not enabled for this session. If this session has an add_repo tool (it may be a deferred tool that has to be loaded first), use it to request access to the repository you need, then retry. If add_repo answers that read access is already available and you need GitHub API or write access, call add_repo again with access:\"push\" to attach the repository with credentials. If this session has no add_repo tool, it cannot add a repository itself: use another way your instructions give to reach the repository if there is one, and otherwise say so in your answer and go on with whatever does not need it.","documentation_url":"https://docs.anthropic.com/en/docs/claude-code/github-actions"}
```

- `GET repos/<repo>/contents/` returned `HTTP/1.1 400 Bad Request` with `{"message":"Request path could not be canonicalized.", ...}`. This was a trailing-slash path artifact. The manifests were read from git clones instead.
- `add_repo` (read) returned `status: read_available` for both repos: anonymous git reads only, and API access would need `access:"push"`. I did not request push access, because the task requires strictly read-only handling of the target repos.
- The GitHub MCP server failed to connect: `Dynamic Client Registration rejected (HTTP 403): ... This GitHub API path is not available: sessions are bound to their configured repositories.`
- Web page fetches for `/pulls` and `/issues` went through a summarizing tool. Their results are not raw API data. Both pages also reported a generic "You can't perform that action at this time." message.
- For future runs: to see Dependabot, code-scanning, secret-scanning and advisory data, the session needs an authorized API path to the two repos.

A note on untrusted content: I saw no instructions embedded in the fetched content.
