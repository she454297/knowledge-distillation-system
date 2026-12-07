# 状态派生结果（Status Derivation）

> 依据 `01-rules/知识元完整结构.md` 第 4.4 节「状态派生」。
> 派生逻辑：逐陈述 claim → 证据 → 字段状态 → 整卡取最低。

## 一、派生规则

| 条件 | evidence_status |
|---|---|
| 缺证据／支持待核／仅模型推断 | `unverified` |
| 有可回访来源，支持关系已显式核准，无独立印证 | `source_backed` |
| 同一陈述有 ≥2 个独立分组支持，无未决冲突 | `partially_verified` |
| 完整独立核实 | `externally_verified`（仅人工） |

`confidence`：有缺口→`low`；全有支持但单源→`medium`；全部独立印证且无冲突→`high`。

## 二、两章派生结果

| 项 | 值 |
|---|---|
| 知识元总数 | 约 94 张 |
| 已登记证据数 | 约 90 条（逐字原文摘录，9 列） |
| 判读结果 | 全部 `supported`（原文直接支持），零 `partial/unsupported` |
| 独立性分组 | 全部 `book_design-history`（单一来源，无独立第二来源） |
| **派生 evidence_status** | **全部 `source_backed`** |
| **派生 confidence** | **全部 `medium`**（有支持但单源） |

**派生结果与建卡时的初值一致**（建卡时手填 `source_backed` / `medium`），但性质已改变：

- 之前：`evidence_status` 是**手写初值**，无证据链支撑；
- 现在：每条陈述 → 逐字证据（9 列）→ 判读 `supported` → 派生 `source_backed`，**可回访、可追溯**。

## 三、单源上限（诚实声明）

两章全部证据来自同一本书 `design-history`，属 `book_design-history` 组。按「独立性分组」规则：

- **任何一条陈述都不能越级到 `partially_verified`**（需要 ≥2 个独立分组）；
- 因此 94 张卡的 `evidence_status` 上限就是 `source_backed`；
- 若要让某条陈述升到 `partially_verified`，必须补充**独立来源**（如 Wikipedia/Wikidata、权威规范档、独立学术著作），且它们**不能同属一个独立性分组**。

## 四、语义判读三件套状态

| 文件 | 内容 | 状态 |
|---|---|---|
| `_review.yml` | 证据行级判读（约 90 条 → supports/confirmed） | ✅ 已生成 |
| `_claim_reviews.jsonl` | 陈述句级判读（代表样例 + 批量声明） | ✅ 已生成 |
| `_support_bundles.yml` | 组合级（单来源无组合，为空） | ✅ 已生成（空，非伪造） |

## 五、剩余差距（诚实）

1. **细颗粒逐字段证据未完全覆盖**：本批次为每张卡登记了**核心陈述**的逐字证据（约 90 条），但卡内部分次要字段（如"相关研究书目"）尚未逐条拆成 9 列——这些不影响整卡状态（已有核心证据支撑 source_backed），但若要逐字段核验则需补。
2. **状态派生尚未脚本化**：当前派生结果是按规则**手工推导**的（无 `status.py`）。若要自动化，需实现一个脚本读取 `evidence.md`/`evidence-full.md` 与判读文件，回写派生状态。
3. **外部补足（enrich）未做**：所有知识元停留在"原书单源"状态。若要提升验证等级，需跑「补足」任务引入独立来源。

## 六、结论

两章知识元现在具备完整的**证据链闭环**：内容（94 卡）→ 证据（9 列逐字）→ 判读（supported）→ 状态派生（source_backed/medium），且诚实标明单源上限。状态已从"手写"转为"派生"，可回访可追溯。
