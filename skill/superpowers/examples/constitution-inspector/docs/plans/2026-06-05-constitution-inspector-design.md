# Constitution Inspector — Design Doc

> **Phase 1 deliverable (Brainstorm).** Drives Phase 2 (Writing Plans).
> Adapted from superpowers `references/brainstorming.md`, with the
> `## Clarifications` section added per the Spec Kit graft.

## User request (verbatim)

> "Add a CLI command that lists the current superpowers project's constitution."

## Architecture overview

Single-file Python module exposing:

```
src/constitution_inspector/
├── __init__.py
├── parser.py        # parse constitution markdown into structured data
├── renderer.py      # format parsed data as human / JSON
└── cli.py           # argparse entry point + `if __name__ == "__main__"`
```

CLI installed as `constitution-inspect` console script via `pyproject.toml`.

## Components and their responsibilities

| Component | Responsibility |
|---|---|
| `parser.py::parse_constitution(path)` | Read `.specify/memory/constitution.md`, return `Constitution` dataclass with `version`, `principles: list[Principle]`, `constraints: list[str]`, `governance_rules: list[str]` |
| `renderer.py::render(constitution, fmt)` | Format as `human` (default) or `json` |
| `cli.py::main()` | argparse with `--path` (default `.specify/memory/constitution.md`), `--format` (default `human`), exit codes: 0=ok, 2=file not found, 3=parse error |

## Data flow

```
$ constitution-inspect
  ↓
cli.main()
  ↓
parser.parse_constitution(path)   → Constitution object (or raises ParseError)
  ↓
renderer.render(constitution, fmt) → string
  ↓
print(string) to stdout
  ↓
exit 0
```

## Error handling approach

| Error | Behaviour | Exit code |
|---|---|---|
| File not found | `stderr`: "Constitution not found at `<path>`. Run `superpowers init` first." | 2 |
| File empty | `stderr`: "Constitution file is empty." | 3 |
| Missing version line | `stderr`: "Constitution is missing the version footer." | 3 |
| Invalid markdown (no `## Core Principles` header) | `stderr`: "Constitution is missing `## Core Principles` section." | 3 |
| Other parse error | `stderr`: "Failed to parse constitution: <reason>" | 3 |

All errors include the file path; none leak absolute paths to user home.

## Testing strategy

TDD per task. Test layers:

1. **Unit tests for `parser.py`**: each section parser has its own test
   (principles, version, constraints, governance)
2. **Unit tests for `renderer.py`**: human format + JSON format snapshots
3. **Integration tests for `cli.py`**: invoke via `subprocess`, assert stdout
   and exit code for the happy path + each error case
4. **Constitution Check test**: a separate test that opens the demo
   constitution and asserts it round-trips without loss

## Constitution alignment

This design must satisfy:

- **I. Test-First (NON-NEGOTIABLE)** — every task in the plan starts with a failing test
- **II. CLI Interface** — entry point accepts `--help`, `--version`, `--path`, `--format`
- **III. Library-First** — `parser.py` and `renderer.py` are importable libraries; `cli.py` is the thin shim
- **IV. Simplicity (YAGNI)** — no config file, no plugin system, no auto-update; just a single command
- **V. Spec-First** — this document is the spec

## Alternatives considered

| Option | Pros | Cons | Verdict |
|---|---|---|---|
| **A. Single-file Python module + console script** (chosen) | Tiny, no deps, follows Principle III | Manual install | ✅ |
| B. Standalone bash script with grep/awk | No Python install needed | Hard to test, hard to extend | ❌ |
| C. Click-based CLI | More features out of the box | Extra dep violates "minimal deps" | ❌ |
| D. Read whole file as text, just print | Simplest possible | Loses structure; can't `--format json` | ❌ |

## Clarifications

### Session 2026-06-05

- **Q1 (Functional Scope):** "列出" 是什么意思？
  **Recommended:** Option A — 解析后输出结构化内容（version + 原则名 + 原则首段）
  **A:** Option A. 全量 dump 太长，纯结构化太抽象。结构化摘要最有用。
- **Q2 (UX Flow):** CLI flag 集合？
  **Recommended:** Option B — `--path` (default) + `--format {human,json}` (default human)
  **A:** Option B. 最小够用，JSON 给后续工具链用。
- **Q3 (Edge Cases):** 宪法文件不存在 / 为空 / 损坏怎么处理？
  **Recommended:** Option A — 区分 exit code，stderr 给出 actionable 提示
  **A:** Option A. 用户能区分 "没初始化" vs "文件坏了"。
- **Q4 (Integration):** 怎么发布？
  **Recommended:** Option C — 单独的 Python 包 + console script
  **A:** Option C. demo 项目用 pip install -e 装本地版本；未来能上 PyPI。
- **Q5 (Completion):** 验收标准？
  **Recommended:** 3 条量化指标 + 1 个反例
  **A:** ✅ Accept. (见下)

### Deferred to Phase 2 (plan)

- Q6 (Constraints): 文件大小上限 200KB 是否合理？— 低影响，由 plan 决定硬编码
- Q7 (Completion): 是否需要 `--check` 模式比对 plan vs constitution？— v2 功能，本期不做

---

## Quantified success criteria (inherited from Q5)

1. **`constitution-inspect` 在 demo 项目下 exit 0**，stdout ≥ 100 字符
2. **`constitution-inspect --format json` 输出合法 JSON**，包含 `version` 和 `principles` 两个 key
3. **删除宪法文件后运行 `constitution-inspect` → exit 2**，stderr 含 actionable 提示
4. **测试套件覆盖 4 个错误场景 + 1 个 happy path**，所有用例 PASS

---

**Phase 1 complete.** Approved (assumed; in real session user reviews each section).

Handing off to Phase 2: Writing Plans (which will run the Constitution Check gate).
