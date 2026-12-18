# Workhunter v2.0 当前状态

2026-12-18 核对默认分支和公开 Issue。规范 1.1，八项选择 `ABAAAAAB` 不变。开工先比对目标分支、最新 Issue 和用户按编号给出的验收结论。

## 1. 当前结论

- 默认分支收录规格、初始配置和检查。不要把这个分支缺少应用代码推断成整个项目尚未启动。工程骨架 [#6](https://github.com/caor3693-cmyk/Workhunter-v2.0/issues/6) 和 G0 [#1](https://github.com/caor3693-cmyk/Workhunter-v2.0/issues/1) 均已关闭。
- [G1](https://github.com/caor3693-cmyk/Workhunter-v2.0/issues/2)、[G2](https://github.com/caor3693-cmyk/Workhunter-v2.0/issues/3)、[G3](https://github.com/caor3693-cmyk/Workhunter-v2.0/issues/4) 标记受阻，[G4](https://github.com/caor3693-cmyk/Workhunter-v2.0/issues/5) 尚待排期。十校扩展 [#12](https://github.com/caor3693-cmyk/Workhunter-v2.0/issues/12) 标记进行中。[正式发布 #18](https://github.com/caor3693-cmyk/Workhunter-v2.0/issues/18) 受阻，日期不触发上线。
- [#19](https://github.com/caor3693-cmyk/Workhunter-v2.0/issues/19) 已关闭，[#19 的配置回执](https://github.com/caor3693-cmyk/Workhunter-v2.0/issues/19#issuecomment-6107287570) 记录了两个原生视图。实际可访问性、当前字段和权限要在已授权环境核对。不要按初始配置重复创建。

以上仅记录问题状态。Issue 关闭不能代替用户验收记录，仓库未提供完整运行环境、实时覆盖率或正式上线凭证。

## 2. 实际管理入口

| 入口 | 用途 |
| --- | --- |
| [仓库](https://github.com/caor3693-cmyk/Workhunter-v2.0) 与 [实际 Issue](https://github.com/caor3693-cmyk/Workhunter-v2.0/issues/) | 核对目标分支、标签、反馈、实现与最新阻塞 |
| [任务看板](BOARD.md) 与 [路线图](ROADMAP.md) | 首批 19 项索引、原目标日期、依赖与阶段关系 |
| [手工核验](MANUAL_QA.md) | 36 项，逐次记录场景、版本和反馈。每轮复用已有 Gate Issue |
| [初始配置](../config/project.json) 与 [接续步骤](PROJECT_SETUP.md) | 初始状态只供对照，不能覆盖后续进展 |

## 3. 下一步

从最早仍未通过的 Gate 和关联反馈接续，先核实修复版本和允许范围。环境受阻时记录阻塞，其他独立任务继续。每阶段按 [TASKS 第 6 节](TASKS.md#6-可直接交给-codex-的指令) 更新验收包和跟踪记录。

## 4. 环境与数据

按 [合同](CONTRACTS.md) 分开核对私有 Site、隔离开发 API 与新库、生产和只读 MCP 的项目、代码及数据身份。开发 API 不通会阻塞真实验收。十校种子不证明真实覆盖，受限来源按 Q5A 标明并支持官方材料补录。旧插件、样例、旧站均不能代替新链路证据。

## 5. 发布与旧资产

按 [发布单](https://github.com/caor3693-cmyk/Workhunter-v2.0/issues/18) 和 [人工核验条件](MANUAL_QA.md) 执行。保留旧库和原文的只读归档政策。核对备份、冻结、仓库归档、Site 验收、正式切换、线上复验和自然运行观察的独立证据。未核实的动作保持待核。
