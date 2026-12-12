<!-- The curated spotlight block for README.md.
     Everything else in README.md is generated from rctruta.github.io/data by
     tools/build_github_readme.py.
     featured-repos: https://github.com/rctruta/contribeross, https://github.com/rctruta/sql-benchmarks-dagster -->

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
