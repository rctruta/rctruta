<!-- The curated spotlight block for README.md.
     Everything else in README.md is generated from rctruta.github.io/data by
     tools/build_github_readme.py.
     featured-repos: https://github.com/rctruta/contribeross, https://github.com/rctruta/sql-benchmarks-dagster -->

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
