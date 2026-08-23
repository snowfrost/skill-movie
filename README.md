# AI 影视创作套件 / OpenClaw Filmmaking Suite

> 多 skill GitHub 仓库（`skill-movie`）· 版本 `1.0.0` · 作者 `snowfrost`

整合自 8 个已安装 skill 包：导演工作流 70% 便携包（含 43 个专项子技能）+ 7 个独立包（minimax-h3 提示词、global-skill-evolution、score-and-mix-picture 配乐混音、performance-scene-director 情绪导演、im2-clean-image 生图提质、prompt-contamination-guard 提示词防污染、longform-skill-distiller 知识蒸馏）。

## 安装方式

**① 一行命令（推荐，按子技能安装）**

```bash
npx skills add snowfrost/skill-movie@<skill-name>
```

例如：`npx skills add snowfrost/skill-movie@director-workflow-70`

**② 一键安装全部（跨平台脚本）**

```powershell
powershell -ExecutionPolicy Bypass -File install.ps1
```

```bash
bash install.sh
```

脚本会把 `./<每个 skill 目录>` 复制到 `~/.workbuddy/skills/`，已存在的先自动备份到 `~/.workbuddy/skill-backups/`。

**③ 手动复制**：把本仓库任意 skill 目录复制到 `~/.workbuddy/skills/` 即可。

## 子技能清单（共 50 个）

| # | 技能 | 分类 | 说明 |
|---|------|------|------|
| 1 | `director-workflow-70` | 导演工作流(入口) | Portable 70-percent director-workflow orchestrator for fil… |
| 2 | `action-choreography-reference` | 动作/打斗 | Mandatory action-physics baseline for substantial film/AI-… |
| 3 | `action-rhythm-editing` | 动作/节奏 | Mandatory rhythm/editing baseline for substantial film/AI-… |
| 4 | `action-showcase-direction` | 动作/展示 | Direct pure-action AI videos built around weapons, armor f… |
| 5 | `aesthetic-style-intelligence` | 美学/风格 | Track, evaluate, and distill current and historical aesthe… |
| 6 | `ai-material-realism` | 材质/写实 | Mandatory baseline for every AI image/video visual prompt:… |
| 7 | `ai-video-iteration-doctor` | 质检/复盘 | Diagnose AI video/image generation failures and prescribe … |
| 8 | `ai-video-output-review` | 质检/复盘 | Inspect and diagnose generated AI video outputs after rend… |
| 9 | `ai-video-prompt-director` | 提示词/导演 | Orchestrate Liu's AI video workflow, also called 导演模式, 片场模… |
| 10 | `ai-video-prompt-preflight` | 提示词/预检 | Mandatory final preflight layer before any generation-read… |
| 11 | `bounded-explore-select` | 探索/选型 | | |
| 12 | `character-continuity-bible` | 角色一致性 | Mandatory continuity layer for film/AI-video tasks with re… |
| 13 | `cinema-language-atlas` | 电影语言 | Research, organize, and apply reusable film-language knowl… |
| 14 | `cinematic-audiovisual-language` | 视听语言 | Mandatory baseline for substantial film, AI-video, storybo… |
| 15 | `cinematic-music-sound-design` | 配乐/声音 | Mandatory sound layer for substantial film, AI-video, trai… |
| 16 | `cinematic-vfx-director` | 特效 | Design, route, compile, and audit cinematic visual effects… |
| 17 | `constraint-input-router` | 约束输入 | | |
| 18 | `creative-anchor-director` | 创意锚点 | Proactively discover, research, select, and combine high-d… |
| 19 | `creative-research-first` | 调研 | Front-load web research before substantial creative prompt… |
| 20 | `cross-shot-consistency-audit` | 跨镜头一致性 | | |
| 21 | `entity-continuity-system` | 实体一致性 | | |
| 22 | `film-breakdown-distiller` | 影片拆解 | Discover, analyze, and distill films, scenes, clips, refer… |
| 23 | `high-tension-shot-design` | 张力镜头 | Add strong visual tension to AI image and video prompts th… |
| 24 | `invariant-exploration-director` | 探索/不变性 | | |
| 25 | `jimeng-sd2-prompting` | 即梦提示词 | Create, rewrite, diagnose, and structure prompts for Jimen… |
| 26 | `kinetic-action-visual-master` | 动态视觉 | Establish a reusable whole-film visual master for high-ene… |
| 27 | `master-shot-camera-planning` | 运镜规划 | Build or repair a scene's camera plan by selecting indispe… |
| 28 | `mechanical-transformation-design` | 机械变形 | Design believable mechanical and biomechanical transformat… |
| 29 | `minimum-visual-bible` | 视觉圣经 | | |
| 30 | `mokeaigc-v9` | 世界观开发 | 电影感世界观视觉开发工具。把一句灵感、氛围、文化、地点、类型、名字或参考图扩展成一个可信且可持续生成的想象世界，并通… |
| 31 | `production-design-worldbuilding` | 美术/世界观 | Create coherent production design and worldbuilding for AI… |
| 32 | `professional-storyboard-director` | 分镜 | Mandatory storyboard owner for substantial film/video task… |
| 33 | `reference-hunting-board` | 参考搜集 | Build reference-search boards for AI video/image creation.… |
| 34 | `screenwriting-story-craft` | 编剧 | Write and refine local or atomic screenplay units: logline… |
| 35 | `seedance-20` | 视频生成(Seedance) | This skill should be used when creating, improving, or tro… |
| 36 | `seedance-fight-director` | 打斗导演 | 为 Seedance 2.0/Higgsfield 生成、诊断、迭代高强度打斗、动作、武术、剑斗、追逐、超能力战斗、… |
| 37 | `shot-information-progression` | 镜头信息推进 | Design and audit shot-to-shot information progression befo… |
| 38 | `vfx-effect-construction-engine` | 特效构建 | >- |
| 39 | `video-structure-design` | 视频结构 | Design the macro structure of videos before scripting or s… |
| 40 | `visual-calibration-loop` | 视觉校准 | | |
| 41 | `visual-reference-vocabulary` | 视觉参考词汇 | Proactively discover, suggest, preserve, and minimally cla… |
| 42 | `visual-style-aesthetic-direction` | 视觉风格 | Direct universal advanced visual style and aesthetic syste… |
| 43 | `world-visual-development-director` | 世界观开发 | Fused world-first image-development director for IM2/GPT I… |
| 44 | `minimax-h3-prompting` | 视频生成(H3) | Guide a vague idea into a generation-ready MiniMax H3 / Ha… |
| 45 | `global-skill-evolution` | 技能自进化 | Govern and continuously improve a Codex skill stack throug… |
| 46 | `score-and-mix-picture` | 配乐混音 | Analyze a finished or locked picture edit, derive timecode… |
| 47 | `performance-scene-director` | 情绪表演导演 | 统一设计影视情绪表演场景，包括怒戏、哭戏、哀戏、喜戏、乐戏，以及混合情绪表演。用于 AI 视频/图像提示词、Seed… |
| 48 | `im2-clean-image` | 生图(i2i 提质) | Default material, clean-rendering, and negative-prompt hyg… |
| 49 | `prompt-contamination-guard` | 提示词防污染 | Audit and clean model-facing image/video generation prompt… |
| 50 | `longform-skill-distiller` | 知识蒸馏 | Distill a book, long-video transcript, podcast, course, or… |

## 更新与回滚

- 更新：重新跑安装脚本或 `npx skills add` 会覆盖到最新。

- 回滚：安装脚本在覆盖前会把旧版备份到 `~/.workbuddy/skill-backups/`，把对应备份目录拷回 `~/.workbuddy/skills/` 即可。

## 仓库地址

https://github.com/snowfrost/skill-movie
