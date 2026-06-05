# superpowers-spec-kit-hybrid

> **先写规格、TDD 驱动、subagent 协调的软件开发工作流** — 把
> [obra/superpowers](https://github.com/obra/superpowers) 的 subagent 纪律
> 和 [github/spec-kit](https://github.com/github/spec-kit) 的规格质量工具
> 嫁接在一起。

[![许可证: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![版本: 1.0.0](https://img.shields.io/badge/version-1.0.0-green.svg)](CHANGELOG.md)
[![Example: 8/8 tests pass](https://img.shields.io/badge/example-8%2F8%20tests-brightgreen.svg)](examples/constitution-inspector/)

---

## 这是什么？

一个可以**直接替换** `superpowers` skill 的安装包。任何 agent 系统
（Hermes / OpenClaw / 类似的）只要从目录加载 skill 就能用。它会在
你写代码时自动激活，引导你走完 5 个阶段：

```
想法 → 头脑风暴 → 写计划 → subagent 驱动开发（TDD）→ Code Review → 收尾
         │            │
         │            └─ Constitution Check（硬性 gate，从 Spec Kit 嫁接）
         └─ 12 类 taxonomy 扫描 + 5 个问题上限（从 Spec Kit 嫁接）
```

原来的 `superpowers` 回答的是 **"怎么让 subagent 不跑偏？"** — 5 阶段
Pipeline、TDD 强制、双阶段 review。

[Spec Kit](https://github.com/github/spec-kit) 回答的是 **"怎么让规格
不模糊？"** — 12 类模糊点扫描、Constitution Check、Clarifications 增量区。

**这个混合包同时解决两个问题。**

## 为什么需要？

规格再好，agent 不照做等于零；agent 再守纪律，规格模糊它也做不出来。
这两个问题必须一起解决。

任何单独一方都没做到：

| 工具 | 规格质量 | subagent 纪律 |
|---|---|---|
| `obra/superpowers` | 靠 LLM 自觉（开放式头脑风暴，没有量化规格） | ✅ 双阶段 review，TDD 强制 |
| `github/spec-kit` | ✅ 12 类扫描、5 题上限、Constitution Check | 单 agent 执行，测试 optional |
| **这个混合包** | ✅ 继承自 Spec Kit | ✅ 继承自 superpowers |

## 包里有什么

```
superpowers-spec-kit-hybrid-v1.0.0.zip   ← 48 KB，39 个文件，MIT 许可证
└── superpowers/
    ├── SKILL.md                          主入口
    ├── CHANGELOG.md                      v1.0.0 发布说明 + 来源标注
    ├── INSTALL.md                        Hermes / OpenClaw / 其他 agent 安装指南
    ├── LICENSE                           MIT（obra + spec-kit 双重归属）
    ├── templates/
    │   └── constitution-template.md      项目宪法起步模板
    ├── references/
    │   ├── brainstorming.md              +12 类 taxonomy、5 题上限
    │   ├── writing-plans.md              +Constitution Check 硬性 gate
    │   ├── subagent-development.md       +dispatch prompt 里注入 PROJECT CONSTITUTION
    │   ├── tdd.md                        （obra 原版，未改）
    │   ├── systematic-debugging.md       （obra 原版，未改）
    │   ├── finishing-branch.md           （obra 原版，未改）
    │   ├── constitution-authoring.md     新增 — 怎么写项目宪法
    │   ├── plan-template-pitfalls.md     新增 — 3 个环境形 plan 漏洞
    │   └── examples/
    │       └── constitution-inspector.md 走读 worked example
    └── examples/
        └── constitution-inspector/       完整可运行项目，8/8 tests 通过
            ├── README.md
            ├── .specify/memory/constitution.md
            ├── docs/plans/{design,plan}.md
            ├── src/constitution_inspector/{__init__,parser,renderer,cli}.py
            ├── tests/{conftest,test_parser,test_renderer,test_cli,test_smoke}.py
            └── pyproject.toml
```

## 安装

### Hermes / OpenClaw（标准路径）

```bash
unzip superpowers-spec-kit-hybrid-v1.0.0.zip -d /tmp/sp-install
mv /tmp/sp-install/superpowers ~/.hermes/skills/superpowers
```

验证：

```bash
cd ~/.hermes/skills/superpowers/examples/constitution-inspector
python3 -m pip install -e .            # 一次性
python3 -m pytest tests/ -v            # 期望: 8 passed
```

### 其他 agent 系统

参见 [`INSTALL.md`](INSTALL.md) 的 Path B（Cline / Cursor / Claude Code
/ 等等）。这个 skill 就是纯 Markdown — 任何把 `SKILL.md` 当系统提示词
追加的 agent 都能用。

## 它怎么工作（5 阶段 Pipeline）

### 阶段 1：头脑风暴（Brainstorming）

**动笔写代码之前**，agent 会：

1. 摸清项目上下文（文件、文档、最近 commit）
2. 检查/创建 `.specify/memory/constitution.md`（项目宪法）
3. 跑一次 **12 类模糊点扫描**，找出没说清楚的地方（功能范围、安全、
   NFR、数据模型……）
4. 问**最多 5 个高影响的澄清问题**（多选 + 推荐答案），按
   Impact × Uncertainty 排序
5. 提 2-3 个方案 + 各自权衡
6. 写 design doc，里面有一个 `## Clarifications` 增量区（每答一题
   实时写一行）

**硬性 gate**：design 没批准之前，不准写代码。

### 阶段 2：写计划（Writing Plans）

写每个 plan 之前，agent 会：

1. 读 design doc + Clarifications + 项目宪法
2. 跑 **Constitution Check** — 每条原则都要声明 PASS 或"违规但有理由"
   违反 NON-NEGOTIABLE 原则的 plan **直接被阻断**
3. 写逐 task 的 plan，每个 task = 2-5 分钟，包含完整 TDD 步骤
   （写失败测试 → 确认 red → 实现 → 确认 green → commit）
4. **写完后再跑一次 Constitution Check**

**硬性 gate**：plan 没通过之前，不准派 subagent。

### 阶段 3：Subagent 驱动开发

每个 task，agent 派：

1. 一个 **implementer subagent** — 带上 task 文本、plan 文件、**宪法**进 context
2. 一个 **spec-reviewer subagent** — 检查代码是否匹配规格
3. 一个 **code-quality reviewer subagent** — DRY、YAGNI、没有死代码

TDD 在每个 task 里强制。**如果 implementer 遇到 plan 没解决的歧义，
它要停下来报告，而不是瞎猜。**

### 阶段 4：系统化调试

对 bug、测试失败、异常行为，agent 走 4 阶段：
根因调查 → 模式分析 → 假设+验证 → 修复+验证。
**没有根因调查之前，不准动手改。**

### 阶段 5：收尾分支

所有测试通过后，agent 给你 4 个选项：

1. Merge 回主干（本地）
2. Push 并开 PR
3. 保持分支不动（你自己来）
4. 丢弃（需要二次确认）

## 一个真实例子：constitution-inspector CLI

zip 里带一个完整可运行的例子：一个小的 Python CLI，读项目里的
`.specify/memory/constitution.md`，输出版本号 + 原则清单
（人读格式或 JSON）。

**这个端到端 demo 本身就用来验证 v1.0.0**，它的所有产物（宪法、design
doc、plan、源码、测试）都原样收在 `examples/constitution-inspector/` 里。
跑一遍就知道 5 个阶段长什么样。

### 快速跑

```bash
cd examples/constitution-inspector
python3 -m pip install -e .
constitution-inspect                     # 人读格式
constitution-inspect --format json       # 机器可读
python3 -m pytest tests/ -v              # 8/8 tests
```

### 输出示例

```
$ constitution-inspect
Constitution v1.0.0

 [NON-NEGOTIABLE] I. Test-First
 II. CLI Interface
 III. Library-First
 IV. Simplicity
 V. Spec-First
```

## 验证清单（已测过什么）

| 验证项 | 结果 |
|---|---|
| Worked example: 8/8 tests | ✅ PASS |
| Worked example: 5/5 Constitution 原则 | ✅ PASS |
| Worked example: 4/4 D-Q5 验收标准 | ✅ PASS |
| Worked example: `pip install -e .` 可装 | ✅ |
| 所有 markdown 交叉引用全部命中 | ✅ |
| Zip 完整性（`unzip -t`） | ✅ |
| 没有 `__pycache__` / `.pytest_cache` 污染 | ✅ |
| Plan-template pitfalls 沉淀供后续 plan 使用 | ✅ 3 个 pitfalls 已记下 |

## 一个洞察

这个混合 skill 第一次端到端跑（就是 constitution-inspector CLI
这个项目）时，agent **自动生成了**两份上游工具都没有的新 reference：

- `references/plan-template-pitfalls.md` — 从端到端 demo 撞到的 3
  个环境形 plan 漏洞蒸馏
- `references/examples/constitution-inspector.md` — 走读 worked example

这就是 skill 该有的样子：**用一次、产出一份经验、沉淀到下次 plan
writer 的 checklist**。这个混合流水线有 obra 和 spec-kit **单独都没有**
的反馈循环。

## 来源 & 许可证

这个 skill 合并了两个 MIT 许可证的开源作品：

- **[obra/superpowers](https://github.com/obra/superpowers)** —
  原始 5 阶段 Pipeline。TDD、systematic-debugging、finishing-branch
  这几个 reference 完全来自 obra，未改。
- **[github/spec-kit](https://github.com/github/spec-kit)**（2025-09）—
  规格质量工具。Constitution 模板和 constitution-authoring 都从
  Spec Kit 派生，遵循 MIT。

完整来源标注在 [`CHANGELOG.md`](CHANGELOG.md)。

## 版本

SemVer。v1.0.0 是首发。`CHANGELOG.md` 里写了 1.0.0 改了什么、未来
版本要做什么。

## 反馈 / 贡献

安装后 skill 落在 `~/.hermes/skills/superpowers/`。直接编辑 Markdown
文件即可，agent 下次加载会自动拾取。

要修改**项目宪法**（`.specify/memory/constitution.md`，是**你**项目里
的那个文件，不是这个 skill 的），按
`references/constitution-authoring.md` 的治理流程做：版本号 bump
+ 显式批准。
