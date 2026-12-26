# Seedance 2.0 安装包

从 [SKILL.md](SKILL.md) 进入，保留 skills、references、scripts、agents、data、docs、examples、schemas、evals 及其相对位置。28 个子技能按需加载。已有同名安装请先备份。

[中文](docs/README.zh.md) · [日本語](docs/README.ja.md) · [한국어](docs/README.ko.md)

## 离线验收

从本目录运行 `python -B scripts/check_package.py`，或在其他目录传入包根路径。该命令依次运行入口、指南、内容、词表、提示词、状态、连续性、行为约束、评测和归档检查。它不提交生成任务。

- [安装结构](scripts/validate_skills.py) 核对主入口、全部子技能、脚本、引用、样例和评测文件。上游开发树另加 `--development`，该模式还要求网站图、CI 和开发端专属字段。
- [文档检查](scripts/design_audit.py) 默认核对本发行包的指南和链接。上游整站的图像、可访问性与版式审计另加 `--development`。
- [评测场景](evals/evals.json) 包含 114 个输入和人工验收条件，其中 47 个涉及连续性。脚本检查架构、必要字段和案例覆盖。生产表现仍要在指定平台单独验证。
- [合成基准](evals/generation-benchmark.json) 只列待执行案例。不得把示例记录当成生成成绩。

## 时效与授权

[来源登记](references/source-registry.md) 保留真实历史核验日期。离线检查只判断记录结构。需要对外声称当前能力时，先运行 `python -B scripts/source_registry_check.py . --strict` 并核对目标平台的当前一手资料。过期或无法核实时，停在通用文字方案，不承诺模型、价格或时长限制。不要仅为通过检查而刷新日期。

默认交付提示词与节拍表。音频适配器属于可选的 Windows 本地工具，需指定项目并明确授权执行。未安装时可以正常交付文字方案。
