## Ramona C. Truta

[![Portfolio](https://img.shields.io/badge/Portfolio-ramonactruta.com-0f5c63?style=flat-square)](https://ramonactruta.com) [![Empirical Studies](https://img.shields.io/badge/Empirical_Studies-Interactive-1c5d99?style=flat-square)](https://ramonactruta.com/studies.html) [![Contribution Graph](https://img.shields.io/badge/Interactive_Graph-Relate_by_Neo4j-018bff?style=flat-square)](https://ramonactruta.com/graph/) [![Writing](https://img.shields.io/badge/Substack-ramonactruta-ff6719?style=flat-square)](https://ramonactruta.substack.com) [![LinkedIn](https://img.shields.io/badge/LinkedIn-ramonactruta-0a66c2?style=flat-square)](https://linkedin.com/in/ramonactruta) [![ORCID](https://img.shields.io/badge/ORCID-0009--0008--4886--7777-a6ce39?style=flat-square)](https://orcid.org/0009-0008-4886-7777)

Hi, I'm Ramona, an Independent Researcher, Solutions Architect and [Educator](https://ramonactruta.com/teaching.html). I bring over 20 years of rigorous [database engineering](https://ramonactruta.com/work.html#data-engineering) experience to the world of AI; my current focus is on [System Integrity](https://ramonactruta.com/work.html)—applying the strict determinism of data engineering to the probabilistic nature of [AI Agents](https://ramonactruta.com/work.html#agent-evaluation). More to the point, I build [instruments that measure](https://ramonactruta.com/work.html#benchmarking) whether database and AI agents do, and then [publish the experiment alongside the result](https://ramonactruta.com/studies.html). In that way, you can [reproduce it](https://github.com/rctruta/sql-benchmarks-dagster) or show me where I'm wrong. This site is built the same way: generated from structured data, with checks that stop the build on invalid records, unknown taxonomy references, or broken local links and anchors.

---

### Interactive Empirical Studies

| Study | Instrument | Observed Result | Sealed Capsules |
| :--- | :--- | :--- | :--- |
| [**Manual 02 — sqlbenchdag — Interactive Field Manual (v0.4.0)**](https://ramonactruta.com/studies/sqlbenchdag-manual/) | `sqlbenchdag` | One declarative YAML contract hashes config + SQL + AST into an immutable 8-hex ID, runs cold ABBA matrices across 14 registered engines and 20 suites on local NVMe or live AWS S3, enforces 5 fail-closed gates, and seals 12 canonical artifacts per capsule (23 published capsules, including 2,736 EC2/S3 runs and 912 verbatim EXPLAIN ANALYZE plans). · Every downstream surface — zero-clone uvx verify (31.8 ms–46.0 ms), interactive benchplot cubes, 16 FastMCP agent tools, and this site's static study compiler — reads the exact same sealed capsule with zero hand-typed numbers. | 3 SHA-256 |
| [**Study 04 — ClickBench 16M (105 Columns) on EC2: Parquet Row Groups vs. Lance v2.2**](https://ramonactruta.com/studies/clickbench-parquet-vs-lance/) | `sqlbenchdag` | On 16M same-region S3 (8.68 ms RTT), tuning Parquet rg64k (3232.5 KiB footer, 245 RGs) → rg1m (227.4 KiB footer, 16 RGs) speeds DataFusion 56 up 8.49× (Q1), 6.96× (Q2), 5.55× (Q19), 4.25× (Q6), and 4.16× (Q9) — while staying nearly flat on cold NVMe (45.2 ms vs. 37.7 ms). · NEW Q0 (COUNT(*) metadata) isolates pure Thrift-footer parsing even with zero data pages read: DuckDB 2.0 jumps 9.50× on NVMe (13.3 ms → 126.5 ms) and 5.51× on S3 (24.6 ms → 135.5 ms) solely from parsing 25,725 rg64k footer entries. · Lance v2.2 streams 16M rows (105 cols) in 17.71 s (2837.4 MiB) and matches metadata-only Q0 (26.6 ms on S3). | 1 SHA-256 |
| [**Study 03 — Bluesky 16M Variant on EC2: Row-Group Scaling Across Cold NVMe and S3**](https://ramonactruta.com/studies/bluesky-row-group-scaling/) | `sqlbenchdag` | At 1M rows, rg1m creates a 4.82× S3 cliff on dfv (316.0 ms vs. 1.52 s); at 8M rows (8 groups = 1 per core), rg1m stays flat across 8× rows (1.60 s) and beats rg64k (2.08 s). · At 16M rows across all 7 queries (Q1–Q7), dfv beats DuckDB 2.0 by 4.31×–10.64× on S3 and 6.06×–17.87× on cold NVMe, while DuckDB speeds up 21.7%–34.3% moving rg64k → rg1m on filtered post queries (Q4–Q7). · On 16M S3, rg1m beats rg64k on 6 of 7 dfv queries (Q1: 3.15 s vs. 3.59 s); on cold NVMe Q1, rg256k (1.78 s) beats both. | 1 SHA-256 |
| [**Manual 01 — contribeross — Interactive Field Manual (v0.3.9)**](https://ramonactruta.com/studies/contribeross-manual/) | `contribeross` | Modeling issues, PRs, diff hunks, workflows, AST imports, git co-changes, and governance files inside one portable Relate (.rl) file answers preflight collision checks in 9.3 ms, Tarjan SCC cycle audits in 0.5 ms, and issue-author batch queries in 1.6 ms across CLI, Web UI, CI, and 14 read-only FastMCP tools. | 2 SHA-256 |
| [**Study 02 — Measuring Parquet Variant across DataFusion and DuckDB**](https://ramonactruta.com/studies/parquet-variant/) | `sqlbenchdag` | DataFusion (dfv) speeds up 1.6×–4.1× over shared shredded Parquet; DuckDB 2.0 native storage wins Q1 and Q3–Q6 in 17.0 ms–39.8 ms after a 23.9 s ingest; 6-field sparse zstd(3) writes finish faster and smaller than 5-field envelope (1.673 s / 109.1 MiB vs. 2.164 s / 114.9 MiB). | 6 SHA-256 |
| [**Study 01 — Measuring Quack — DuckDB's client-server protocol against PostgreSQL**](https://ramonactruta.com/studies/quack-protocol/) | `sqlbenchdag` | Pushdown beats PostgreSQL 4.4× at 100K rows and 13.2× at 10M rows (155.0 ms vs. 2.05 s) while holding a flat ~1.9× factor vs. in-process DuckDB; attach degrades 2.6× → 9.5× across 100K → 10M rows. | 4 SHA-256 + OTS |

*Compiled deterministically from sealed CSV capsules (zero hand-typed numbers). [Browse all 6 interactive studies →](https://ramonactruta.com/studies.html)*

---

### Published Packages

| Package | Registries |
| :--- | :--- |
| [**sqlbenchdag**](https://github.com/rctruta/sql-benchmarks-dagster) | [PyPI](https://pypi.org/project/sqlbenchdag/) · [MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=sqlbenchdag) |
| [**contribeross**](https://github.com/rctruta/contribeross) | [PyPI](https://pypi.org/project/contribeross/) · [GitHub Marketplace](https://github.com/marketplace/actions/contribeross) · [MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=contribeross) |
| [**ai-agent-utils**](https://github.com/rctruta/ai-agent-utils) | [PyPI](https://pypi.org/project/ai-agent-utils/) |
| [**ai-sec-gate**](https://github.com/rctruta/ai-sec-gate) | [PyPI](https://pypi.org/project/ai-sec-gate/) · [GitHub Marketplace](https://github.com/marketplace/actions/ai-sec-gate) |
| [**ashby-location-filter**](https://github.com/rctruta/ashby-location-filter) | [npm](https://www.npmjs.com/package/ashby-location-filter) · [MCP Registry](https://registry.modelcontextprotocol.io/v0/servers/io.github.rctruta%2Fashby-location-filter/versions/latest) |
| [**benchplot**](https://github.com/rctruta/benchplot) | [PyPI](https://pypi.org/project/benchplot/) |

---

### Featured

#### `contribeross` — embedded OSS preflight & contributor provenance graph

[**contribeross**](https://github.com/rctruta/contribeross) · [Interactive Contribution Graph](https://ramonactruta.com/graph/) · [PyPI](https://pypi.org/project/contribeross/) · [GitHub Marketplace](https://github.com/marketplace/actions/contribeross) · [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers/io.github.rctruta%2Fcontribeross/versions/latest) · `uvx contribeross`

Built on [Relate by Neo4j](https://github.com/relatedb/relate) (`relate-db`), `contribeross` stores a repository's PRs, hunk line ranges, issues, governance files, workflows, AST imports, cross-repo timeline refs, and security findings in a single portable `.rl` file — zero database server, zero Docker, zero external keys to query.

- **Single-repo preflight & DAG audit:** detects colliding open PRs, dead-code scripts, circular imports, hidden Committer/PMC roles, cross-repo references, and actionable security findings before branching.
- **Contributor provenance graphs:** exports batched GitHub GraphQL totals + verified PyPI/npm/MCP artifacts into a standalone zero-CDN SVG explorer — [live at ramonactruta.com/graph/](https://ramonactruta.com/graph/).
- **Human, CI & agent surfaces:** GitHub Marketplace composite action, interactive Web UI, 14-tool read-only FastMCP server (`uvx contribeross mcp`), and prompt-injection-hardened Markdown handoff briefs.

#### `sqlbenchdag` — reproducible SQL benchmarking laboratory

[**sql-benchmarks-dagster**](https://github.com/rctruta/sql-benchmarks-dagster) · [Interactive Studies](https://ramonactruta.com/studies.html) · [PyPI](https://pypi.org/project/sqlbenchdag/) · [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers/io.github.rctruta%2Fsqlbenchdag/versions/latest) · `uvx sqlbenchdag verify`

Cross-engine, cross-format Dagster laboratory where every experiment is a capsule addressed by an 8-character SHA-256 fingerprint over its config, normalized SQL, and measurement AST — paired with a Host Quietness Gate, ABBA interleaved runs, loopback HTTP/S3 range-read proxy, offline verification (`uvx sqlbenchdag verify`), and a 16-tool MCP server.

| Study | Headline Finding | Sealed Evidence |
| :--- | :--- | :--- |
| [**Study 02: Parquet Variant**](https://ramonactruta.com/studies/parquet-variant/) | DataFusion (`dfv`) speeds up **1.6×–4.1×** over shared shredded Parquet while DuckDB 2.0 external Parquet sees **0×**; native `.duckdb` wins Q1/Q3–Q6 until mixed `COUNT(DISTINCT)` hits a 200–300× cliff | [`014fb8f6`](https://github.com/rctruta/sql-benchmarks-dagster/tree/main/sql_benchmarks/experiments/results/014fb8f6) · [`75e5b5b8`](https://github.com/rctruta/sql-benchmarks-dagster/tree/main/sql_benchmarks/experiments/results/75e5b5b8) |
| [**Study 02: Write Frontier & RG Cliff**](https://ramonactruta.com/studies/parquet-variant/#write-frontier) | 6-field sparse + `zstd(3)` + `rg256k` beats 5-field envelope on speed & size (`1.673 s` / `109.1 MiB` vs. `2.164 s` / `114.9 MiB`, backing merged [`datafusion-variant#226`](https://github.com/datafusion-contrib/datafusion-variant/pull/226)); 1M-row RGs cost **3.0×–4.7×** on 8 cores | [`5dd448c0`](https://github.com/rctruta/sql-benchmarks-dagster/tree/main/sql_benchmarks/experiments/results/5dd448c0) · [`d60c474a`](https://github.com/rctruta/sql-benchmarks-dagster/tree/main/sql_benchmarks/experiments/results/d60c474a) |
| [**Study 01: Quack Protocol**](https://ramonactruta.com/studies/quack-protocol/) | DuckDB-over-Quack pushdown beats PostgreSQL **4.4× @100K → 13.2× @10M** with a flat ~2× residual traced to server thread cap; attach mode degrades **2.6× → 9.5×** (4 OTS-anchored capsules) | [`902d1277`](https://github.com/rctruta/sql-benchmarks-dagster/tree/main/sql_benchmarks/experiments/results/902d1277) · [`b8e2bfaf`](https://github.com/rctruta/sql-benchmarks-dagster/tree/main/sql_benchmarks/experiments/results/b8e2bfaf) · [`25b0e134`](https://github.com/rctruta/sql-benchmarks-dagster/tree/main/sql_benchmarks/experiments/results/25b0e134) |

[All interactive studies →](https://ramonactruta.com/studies.html) · [Full published-capsule index →](https://github.com/rctruta/sql-benchmarks-dagster/blob/main/docs/published_capsules.md)

---

### Upstream Open-Source Contributions

| Repository | PR | Change | Merged |
| :--- | :--- | :--- | :--- |
| `apache/datafusion` | [#28468](https://github.com/apache/datafusion/pull/28468) | fix(benchmarks): add bench.sh data branch for array_agg_distinct | 2026-12-21 |
| `datafusion-contrib/datafusion-variant` | [#233](https://github.com/datafusion-contrib/datafusion-variant/pull/233) | test: support SLT_COMPLETE=1 to update sqllogictest outputs in place | 2026-12-17 |
| `datafusion-contrib/datafusion-variant` | [#226](https://github.com/datafusion-contrib/datafusion-variant/pull/226) | Add JSONBench Parquet Variant writing benchmarks | 2026-12-16 |
| `apache/datafusion` | [#28008](https://github.com/apache/datafusion/pull/28008) | fix(docs): parse CommonMark code fences in rustdoc_trim.py | 2026-12-09 |
| `apache/datafusion` | [#27842](https://github.com/apache/datafusion/pull/27842) | fix: report invalid input string on 1-arg to_date parse failure | 2026-12-24 |
| `apache/datafusion` | [#27831](https://github.com/apache/datafusion/pull/27831) | fix: return Plan error instead of Internal error when no functions are registered | 2026-11-30 |
| `apache/datafusion` | [#27674](https://github.com/apache/datafusion/pull/27674) | `suggest_valid_function` is non-deterministic and has no edit-distance threshold | 2026-11-28 |

*Showing all 7 merged upstream PRs out of 16 tracked upstream contributions (3 open PRs, 6 upstream issues). [Full upstream log →](https://ramonactruta.com/work.html#upstream-issues)*

---

### Projects by Domain

#### Data Engineering

| Project | Summary |
| :--- | :--- |
| [**contribeross**](https://github.com/rctruta/contribeross) | Embedded Relate by Neo4j (.rl) graph engine for single-repo OSS preflight (PR collisions, dead-code workflows, hidden governance roles, security triage) and zero-CDN cross-repo contributor graph portfolios. [→](https://ramonactruta.com/studies/contribeross-manual/) |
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
| [**sql-benchmarks-dagster**](https://github.com/rctruta/sql-benchmarks-dagster) | Single-engine benchmark scripts compare one branch against another on the same engine; **sqlbenchdag** is a cross-engine, cross-format laboratory built to measure database engines, wire protocols, and storage layouts under verifiable conditions. [→](https://ramonactruta.com/studies/sqlbenchdag-manual/) |
| [**ClickBench 16M: Parquet vs. Lance**](https://ramonactruta.com/studies/clickbench-parquet-vs-lance/) | 1,728 cold ABBA runs (8 official ClickBench regimes, Q0–Q23) on AWS EC2 c7gd.2xlarge (81c8db87): isolates a 4.2×–8.5× Parquet S3 footer cliff invisible on NVMe, a 9.5× Q0 Thrift-footer parsing tax, and DuckDB's 7.5×–10.2× lead on 105-col SELECT *. [→](https://ramonactruta.com/studies/clickbench-parquet-vs-lance/) |
| [**Bluesky 16M Row-Group Scaling**](https://ramonactruta.com/studies/bluesky-row-group-scaling/) | 1,008 cold ABBA runs (all 7 queries, Q1–Q7) on AWS EC2 c7gd.2xlarge (04495d5c): scaling real Bluesky Parquet Variant from 1M to 16M rows turns rg1m from a 4.82× S3 cliff into a 16M S3 winner, while 336 verbatim EXPLAIN ANALYZE plans prove typed Variant scans 99.93% of the 1.63 GiB file on every query. [→](https://ramonactruta.com/studies/bluesky-row-group-scaling/) |
| [**Parquet Variant Study**](https://ramonactruta.com/studies/parquet-variant/) | 18-cell write and cross-engine read matrices over 1M Bluesky Variant rows: DataFusion speeds up 2.2×–4.1× with shredding, DuckDB 2.0 leads in native storage until COUNT(DISTINCT) breaks pushdown, and upstream PR #226 landed the JSONBench writer benchmark. [→](https://ramonactruta.com/studies/parquet-variant/) |
| [**Quack Protocol Study**](https://ramonactruta.com/studies/quack-protocol/) | Pushdown holds a bounded ~2× overhead and beats PostgreSQL 4.4×–13.2× on analytical aggregations; attach mode degrades from 2.6× to 9.5× with scan size. [→](https://ramonactruta.com/studies/quack-protocol/) |
| [**benchplot**](https://github.com/rctruta/benchplot) | A zero-dependency Shadow-DOM bench-plot Web Component and Python package (PyPI) for slicing, plotting, permalink-sharing, and exporting provenance-tagged SVG/CSV charts from multidimensional benchmark cubes. [→](https://ramonactruta.com/work.html#benchplot) |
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
