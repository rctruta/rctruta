## Ramona C. Truta

[![Portfolio](https://img.shields.io/badge/Portfolio-ramonactruta.com-0f5c63?style=flat-square)](https://ramonactruta.com) [![Contribution Graph](https://img.shields.io/badge/Interactive_Graph-Relate_by_Neo4j-018bff?style=flat-square)](https://ramonactruta.com/graph/) [![Writing](https://img.shields.io/badge/Substack-20_essays-ff6719?style=flat-square)](https://ramonactruta.substack.com) [![LinkedIn](https://img.shields.io/badge/LinkedIn-ramonactruta-0a66c2?style=flat-square)](https://linkedin.com/in/ramonactruta) [![ORCID](https://img.shields.io/badge/ORCID-0009--0008--4886--7777-a6ce39?style=flat-square)](https://orcid.org/0009-0008-4886-7777)

Hi, I'm Ramona, an Independent Researcher, Solutions Architect and [Educator](https://ramonactruta.com/teaching.html). I bring over 20 years of rigorous [database engineering](https://ramonactruta.com/work.html#data-engineering) experience to the world of AI; my current focus is on [System Integrity](https://ramonactruta.com/work.html)—applying the strict determinism of data engineering to the probabilistic nature of [AI Agents](https://ramonactruta.com/work.html#agent-evaluation). More to the point, I build [instruments that measure](https://ramonactruta.com/work.html#benchmarking) whether database and AI agents do, and then [publish the experiment alongside the result](https://ramonactruta.com/writing.html). In that way, you can [reproduce it](https://github.com/rctruta/sql-benchmarks-dagster) or show me where I'm wrong. This site is built the same way: generated from structured data, with checks that stop the build on invalid records, unknown taxonomy references, or broken local links and anchors.

---

### Published Packages

| Package | Registries | Install | Security Posture |
| :--- | :--- | :--- | :--- |
| [**contribeross**](https://github.com/rctruta/contribeross) | [PyPI](https://pypi.org/project/contribeross/) · [MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=contribeross) | `uvx contribeross` | [![ai-sec-gate live security posture badge for contribeross](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/rctruta/contribeross/badges/sec-posture.json)](https://github.com/rctruta/contribeross/actions/workflows/ci.yml) |
| [**ashby-location-filter**](https://github.com/rctruta/ashby-location-filter) | [npm](https://www.npmjs.com/package/ashby-location-filter) · [MCP Registry](https://registry.modelcontextprotocol.io/v0/servers/io.github.rctruta%2Fashby-location-filter/versions/latest) | `npm install ashby-location-filter` | [![ai-sec-gate live security posture badge for ashby-location-filter](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/rctruta/ashby-location-filter/badges/sec-posture.json)](https://github.com/rctruta/ashby-location-filter/actions/workflows/ci.yml) |
| [**sqlbenchdag**](https://github.com/rctruta/sql-benchmarks-dagster) | [PyPI](https://pypi.org/project/sqlbenchdag/) · [MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=sqlbenchdag) | `uv add sqlbenchdag` | [![ai-sec-gate live security posture badge for sqlbenchdag](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/rctruta/sql-benchmarks-dagster/badges/sec-posture.json)](https://github.com/rctruta/sql-benchmarks-dagster/actions/workflows/test.yaml) |
| [**ai-sec-gate**](https://github.com/rctruta/ai-sec-gate) | [PyPI](https://pypi.org/project/ai-sec-gate/) · [GitHub Marketplace](https://github.com/marketplace/actions/ai-sec-gate) | `uvx ai-sec-gate check .` | [![ai-sec-gate live security posture badge for ai-sec-gate](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/rctruta/ai-sec-gate/badges/sec-posture.json)](https://github.com/rctruta/ai-sec-gate/actions/workflows/ci.yml) |
| [**ai-agent-utils**](https://github.com/rctruta/ai-agent-utils) | [PyPI](https://pypi.org/project/ai-agent-utils/) | `uv tool install ai-agent-utils` | [![ai-sec-gate live security posture badge for ai-agent-utils](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/rctruta/ai-agent-utils/badges/sec-posture.json)](https://github.com/rctruta/ai-agent-utils/actions/workflows/ci.yml) |

> **Interactive provenance graph:** [Explore all repos, PRs, and verified artifacts →](https://ramonactruta.com/graph/) (built with [`contribeross`](https://github.com/rctruta/contribeross) on [Relate by Neo4j](https://github.com/relatedb/relate)).

---

### Featured

#### `contribeross` — embedded OSS preflight & contributor provenance graph

[**contribeross**](https://github.com/rctruta/contribeross) · [Interactive Contribution Graph](https://ramonactruta.com/graph/) · [PyPI](https://pypi.org/project/contribeross/) · [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers/io.github.rctruta%2Fcontribeross/versions/latest) · `uvx contribeross`

Built on [Relate by Neo4j](https://github.com/relatedb/relate) (`relate-db`), `contribeross` stores a repository's PRs, hunk line ranges, issues, governance files, workflows, and security findings in a single portable `.rl` file — zero database server, zero Docker, zero external keys to query.

- **Single-repo preflight:** detects colliding open PRs, dead-code scripts, hidden Committer/PMC roles, and actionable security findings (`14/17` scanner noise filtered out on Apache DataFusion) before writing code.
- **Contributor provenance graphs:** exports batched GitHub GraphQL totals + verified PyPI/npm/MCP artifacts into a standalone zero-CDN SVG explorer — [live at ramonactruta.com/graph/](https://ramonactruta.com/graph/).
- **Dual human + agent surface:** interactive Web UI, 13-tool read-only FastMCP server (`uvx contribeross mcp`), and prompt-injection-hardened Markdown handoff briefs.

#### `sqlbenchdag` — reproducible SQL benchmarking laboratory

[**sql-benchmarks-dagster**](https://github.com/rctruta/sql-benchmarks-dagster) · [PyPI](https://pypi.org/project/sqlbenchdag/) · [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers/io.github.rctruta%2Fsqlbenchdag/versions/latest) · `uv add sqlbenchdag`

Every experiment is a capsule addressed by an 8-character SHA-256 fingerprint over its config, SQL, and every line of measurement-relevant Python. Cold-cache execution, hard row-count assertions, cryptographic integrity seals, and OpenTimestamps proofs anchored to Bitcoin on the four published Quack capsules.

| Finding | Capsule |
|---|---|
| DuckDB-over-Quack (pushdown) beats PostgreSQL at every scale past the noise floor — 4.4× @100K, 6.1× @1M, 13.2× @10M rows | [`902d1277`](https://github.com/rctruta/sql-benchmarks-dagster/tree/main/sql_benchmarks/experiments/results/902d1277) |
| Attach-mode overhead grows with scan size (2.6× @100K → 9.5× @10M); pushdown stays flat at ~2× | [`b8e2bfaf`](https://github.com/rctruta/sql-benchmarks-dagster/tree/main/sql_benchmarks/experiments/results/b8e2bfaf) |
| That flat ~2× residual is reduced server-side parallelism, not protocol transport | [`25b0e134`](https://github.com/rctruta/sql-benchmarks-dagster/tree/main/sql_benchmarks/experiments/results/25b0e134) |
| Attach mode cannot execute multi-table joins at all; pushdown holds ~1.8× on a 3-way TPC-H join | [`b198363e`](https://github.com/rctruta/sql-benchmarks-dagster/tree/main/sql_benchmarks/experiments/results/b198363e) |

[Full published-capsule index →](https://github.com/rctruta/sql-benchmarks-dagster/blob/main/docs/published_capsules.md)

---

### Upstream Open-Source Contributions

| Repository | PR | Change | Merged |
| :--- | :--- | :--- | :--- |
| `apache/datafusion` | [#28008](https://github.com/apache/datafusion/pull/28008) | fix(docs): parse CommonMark code fences in rustdoc_trim.py | 2026-12-09 |
| `apache/datafusion` | [#27831](https://github.com/apache/datafusion/pull/27831) | fix: return Plan error instead of Internal error when no functions are registered | 2026-11-30 |
| `apache/datafusion` | [#27674](https://github.com/apache/datafusion/pull/27674) | `suggest_valid_function` is non-deterministic and has no edit-distance threshold | 2026-11-28 |

*Showing all 3 merged upstream PRs out of 12 tracked upstream contributions (3 open PRs, 6 upstream issues). [Full upstream log →](https://ramonactruta.com/work.html#upstream-issues)*

---

### Projects by Domain

#### Data Engineering

| Project | Summary |
| :--- | :--- |
| [**contribeross**](https://github.com/rctruta/contribeross) | Embedded Relate by Neo4j (.rl) graph engine for single-repo OSS preflight (PR collisions, dead-code workflows, hidden governance roles, security triage) and zero-CDN cross-repo contributor graph portfolios. [→](https://ramonactruta.com/work.html#contribeross) |
| [**ashby-location-filter**](https://github.com/rctruta/ashby-location-filter) | Multi-company job search and canonical location filter for public Ashby job boards, powered by a zero-dependency Unicode CLDR (`Intl.DisplayNames`) normalizer and scope classifier (`global`, `country`, `region`, `metro`), daily GitHub Actions diff tracking, an npm package, and an MCP server. [→](https://ramonactruta.com/work.html#ashby-location-filter) |
| [**rctruta.github.io**](https://github.com/rctruta/rctruta.github.io) | The repository powering this website is built as a data modeling project. [→](https://ramonactruta.com/work.html#site-infrastructure) |

#### AI Security

| Project | Summary |
| :--- | :--- |
| [**ai-sec-gate**](https://github.com/rctruta/ai-sec-gate) | Zero-dependency security posture verifier, semantic crypto/auth analyzer, behavioral KDF test helper library (`ai_sec_gate.testing`), and active hook prover for repositories written with AI coding agents. [→](https://ramonactruta.com/work.html#ai-sec-gate) |
| [**nodes26**](https://github.com/rctruta/nodes26) | Controlled, reproducible experiments trace a false claim from document to agent answer, then expose a failure in the agent's source-verification tools. [→](https://ramonactruta.com/work.html#nodes26) |
| [**ai-agent-utils**](https://github.com/rctruta/ai-agent-utils) | Boilerplate and security guidelines for collaborating safely with autonomous coding agents, with the gates already enforced rather than written down and hoped for. [→](https://ramonactruta.com/work.html#agent-tools) |
| [**adversarial-judgement-research**](https://github.com/rctruta/adversarial-judgement-research) | Metatracing engine and execution traces for structural failure modes in multi-agent LLM consensus pipelines: status bias, persona bleed, frame break, axiomatic refusal, consensus contagion, semantic camouflage. [→](https://ramonactruta.com/work.html#consensus-contagion) |
| [**ai-security-testbed**](https://github.com/rctruta/ai-security-testbed) | A deterministic matrix engine for adversarial audit of multi-agent pipelines: temperature 0, replication, status and thinking-budget sweeps, rule-based grading. 416 traces across frontier and local models. [→](https://ramonactruta.com/work.html#security-testbed) |

#### Benchmarking

| Project | Summary |
| :--- | :--- |
| [**sql-benchmarks-dagster**](https://github.com/rctruta/sql-benchmarks-dagster) | Every experiment is a capsule addressed by an 8-character SHA-256 fingerprint over its config, SQL, and every line of measurement-relevant Python. [→](https://ramonactruta.com/work.html#sqlbenchdag) |
| [**Result Transport (ADBC)**](https://github.com/rctruta/sql-benchmarks-dagster/tree/main/sql_benchmarks/experiments/results/af6ba593) | On primitive columns the row path is level with Arrow; on jsonb at 10M rows it is 6.9× slower, because it builds a Python object per value. [→](https://ramonactruta.com/work.html#result-transport) |
| [**lakehouse-semantics**](https://github.com/rctruta/lakehouse-semantics) | A suite of 23 correctness probes executed across DuckDB, DuckDB+Delta, PostgreSQL, and Databricks SQL. [→](https://ramonactruta.com/work.html#lakehouse-semantics) |

#### AI Evaluation

| Project | Summary |
| :--- | :--- |
| [**harness-bench**](https://github.com/rctruta/harness-bench) | Parses an agent's tool surface, runs content-addressed study contracts against it, traces every turn and grades deterministically — 16 studies, 7 models, 110+ graded runs. [→](https://ramonactruta.com/work.html#harness-bench) |
| [**malloy-publisher-agent-study**](https://github.com/rctruta/malloy-publisher-agent-study) | The Malloy Publisher ships agent skills alongside its MCP server. [→](https://ramonactruta.com/work.html#malloy-study) |
| [**bauplan-agent-parse-study**](https://github.com/rctruta/bauplan-agent-parse-study) | Per-turn agent traces against a commercial lakehouse platform. Surfaced three defects I reported upstream — #369, #370, #371 — including an error message that actively sends an agent in the wrong direction. [→](https://ramonactruta.com/work.html#agent-traces) |
| [**agent-telemetry**](https://github.com/rctruta/agent-telemetry) | A local analytics package that parses raw JSONL session transcripts from coding agents (Claude Code) into un-opinionated process metrics: `tool_calls_per_turn`, `reads_before_first_edit`, `repeated_commands`, `error_rate`, `seconds_to_first_write`, and `edit_revisits`. [→](https://ramonactruta.com/work.html#agent-telemetry) |
| [**podcast-rag**](https://github.com/rctruta/podcast-rag) | Ask a question about a podcast, get an answer and a link to the exact second someone said it. LanceDB, local-first, no cluster and no API key. Built a labelled eval set and found it answering 17 of 20 questions its sources couldn't support; recalibrated precision 0.56 → 0.87. [→](https://ramonactruta.com/work.html#rag-accuracy) |
| [**music_recommendation_system**](https://github.com/rctruta/music_recommendation_system) | Top-10 song recommendation over the Million Song Dataset Taste Profile Subset: two million listening events, ten thousand songs. [→](https://ramonactruta.com/work.html#music-recommender) |

---

### Writing

- [Measuring Parquet Variant Across DataFusion and DuckDB](https://ramonactruta.substack.com/p/measuring-parquet-variant-across) — Parquet Variant shredding pays off only when the reader pushes field access into subcolumns: DataFusion speeds up 2.2×–4.1× over shared Parquet, DuckDB 2.0 leads in native storage (14–39 ms) until mixed COUNT(DISTINCT) breaks pushdown, and 1M-row row groups cost 3×–4.7× read latency on 8 cores.
- [Why does a job board show more postings for Toronto than for Canada?](https://ramonactruta.substack.com/p/why-does-a-job-board-show-more-postings) — In Cohere's public job feed, 38 postings list a location named Canada and 84 have Canada in a listed location's address. The difference matters for what candidates expect a country filter to find.
- [A README is a Set of Falsifiable Claims](https://ramonactruta.substack.com/p/a-readme-is-a-set-of-falsifiable) — Testing mine found a security command that never worked.
- [Measuring Quack: DuckDB's New Client-Server Protocol](https://ramonactruta.substack.com/p/measuring-quack-duckdbs-new-client) — Pushdown holds a bounded ~2x overhead and beats PostgreSQL on analytical aggregations; attach mode does not scale, and cannot join at all.
- [The Job That Wasn't](https://ramonactruta.substack.com/p/the-job-that-wasnt-how-ai-companies) — When you apply for a gig job in AI, you might be the product — not the candidate.

*Showing latest 5 of 20 essays · [All writing →](https://ramonactruta.com/writing.html)*

### Speaking

- **Neo4j NODES** — *Structure Is Not Security: Poisoning Graph-Based Agent Memory Through the Extraction Pipeline* · virtual · November 12, 2026
- **Canadian Women in Cybersecurity** — *Consensus Contagion: Status Bias and the RLHF Tax in Agentic AI Routing Nodes* · Toronto · May 26, 2026
- **AI Tinkerers Toronto** — *Semantic Laundering: Agentic Memory* · Toronto · February 26, 2026
- **AI Tinkerers Toronto** — *Blueberry Muffin: Agent Memory Injection* · Toronto · January 29, 2026

*Showing latest 4 of 7 talks · [All speaking →](https://ramonactruta.com/speaking.html)*

<!-- Generated by tools/build_github_readme.py from rctruta/rctruta.github.io data contracts.
     Edit rctruta.github.io/data/ or FEATURED.md, then re-run tools/build_github_readme.py. -->
