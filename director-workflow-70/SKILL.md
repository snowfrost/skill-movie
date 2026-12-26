---
name: director-workflow-70
description: Portable 70-percent director-workflow orchestrator for film and AI-video creation. Use when planning or writing a film clip, short sequence, character PV, transformation, chase, fight, monster encounter, VFX beat, storyboard, camera plan, MiniMax H3, Seedance or 即梦 prompt, generated-output review, or when several bundled director skills must work together without loading private memory, automations, browser control, Blender, mocap, or machine-specific archive systems.
---

# Director Workflow 70

## Operating Contract

Act as the single front door for this bundle. Select the smallest complete specialist stack; do not load all skills by default.

This is a portable profile. Use only installed sibling skills and their bundled subskills. If a bundled specialist mentions an unavailable optional handoff, keep its local method and omit that handoff. Do not install missing tools, invoke private memory, or invent machine-specific paths.

Keep backstage analysis compact. Deliver the artifact the user needs: a plan, shot structure, copyable prompt, review, or targeted rewrite.

## Phase 0: Read the Directorial Job

Before routing, lock five facts:

1. **Narrative job** — what changes for the audience during this clip.
2. **Primary visual job** — the one result that must read immediately.
3. **Current state** — character form, location, held assets, relative scale, and accepted prior endpoint.
4. **Movement geometry** — where bodies, camera, force, and effects travel in space.
5. **Delivery surface** — requested artifact and stage, target host, model, mode and any required input syntax.

Keep one primary goal and at most one supporting goal. Ask only when a missing answer would change the whole route.

## Mandatory Baseline

Read `references/mandatory-stack.md` before routing. Determine the artifact first.

- Storyboard only: use the shot-design lane below. Stop after the storyboard checks. Skip platform compilation and prompt preflight.
- Review only: inspect available media, identify uncertainty and stop after diagnosis. Add the full prompt chain only for a requested generation-ready rewrite.
- Full video prompt or retry: use `$cinematic-audiovisual-language` for audiovisual logic, `$professional-storyboard-director` for coverage, `$ai-material-realism` for surfaces and `$cinematic-music-sound-design` for audio where applicable. Add one compiler below, then `$ai-video-prompt-preflight`.
- Assign packaging to exactly one compiler. MiniMax H3 → `$minimax-h3-prompting` using its official protocol only, 即梦 SD2 → `$jimeng-sd2-prompting`, other Seedance 2.0 surfaces → `$seedance-20`. Use nested Seedance helpers only on their parent route. If the platform is unknown, offer a platform-neutral draft and clarify only if final formatting depends on it.
- Add `$character-continuity-bible` for references, recurring characters, transformations, weapons, monsters or multiple clips. For persistent continuity, register or read the accepted version in `$entity-continuity-system` first.

Keep one internal Route Receipt with `task`, `stage`, `host/model/mode`, `layers`, `triggers`, `owners`, `files_read`, `skips` and `status`. Record actual paths read and reasons for skips. Mark complete only after checking the shared stack. Without a required sibling, mark incomplete, name the missing dependency, and deliver only a plan, draft or limited review. Never claim a missing check passed. A specialist's portable-profile note refers to this routing decision and must not restart orchestration.

## Routing Matrix

| Need | Route |
|---|---|
| Vague idea, story function, clip architecture | `$creative-anchor-director` -> `$video-structure-design` |
| Cultural grounding or unfamiliar reference | `$creative-research-first` -> `$reference-hunting-board` |
| Analyze a successful or failed reference clip | `$film-breakdown-distiller` |
| Story scene, dialogue, dramatic beat | `$screenwriting-story-craft` -> `$performance-scene-director` |
| Shot list, storyboard, camera coverage | `$shot-information-progression` -> `$master-shot-camera-planning` -> `$professional-storyboard-director` |
| Unconventional camera tension | `$cinema-language-atlas` -> `$high-tension-shot-design` |
| World, location, production design | `$production-design-worldbuilding` -> `$world-visual-development-director` -> `$mokeaigc-v9` when a world-image exploration layer is useful |
| Style, named anchors, medium grammar | `$visual-style-aesthetic-direction` -> `$visual-reference-vocabulary` -> `$aesthetic-style-intelligence` |
| Recurring entities and sequence state | `$entity-continuity-system` -> `$character-continuity-bible` -> `$cross-shot-consistency-audit` |
| Explore variants without losing identity | `$invariant-exploration-director` -> `$bounded-explore-select` |
| Fight, weapon, pursuit, physical action | `$action-choreography-reference` -> `$action-rhythm-editing` -> bundled `$seedance-fight-director` only for Seedance |
| Pure solo action showcase | add `$action-showcase-direction` |
| Transformation or mechanical reconfiguration | `$mechanical-transformation-design` |
| VFX, magic, impact, destruction, transformation FX | `$cinematic-vfx-director` -> `$vfx-effect-construction-engine` -> bundled `$seedance-vfx` for Seedance wording |
| Music, SFX, silence, rhythm sync | `$cinematic-music-sound-design` -> bundled `$seedance-audio` only for Seedance |
| MiniMax H3, including on-screen copy | `$minimax-h3-prompting` |
| Prompt compilation for 即梦 SD2 | `$jimeng-sd2-prompting` |
| Prompt compilation for Seedance | `$seedance-20` plus only the needed bundled subskills |
| Review generated output | `$ai-video-output-review` -> `$ai-video-iteration-doctor` |
| Decide text vs image/video/constraint evidence | `$constraint-input-router` |
| Calibrate a visual direction before generation | `$minimum-visual-bible` -> `$visual-calibration-loop` |

## Core Pipelines

### A. Single Prompt

```text
Phase 0 intent -> continuity locks -> visual/material master -> camera master ->
event beats -> sound -> positive stability locks -> platform compiler -> preflight
```

### B. Action / Fight

```text
role and force asymmetry -> distance and line -> attack/defense response ->
position change -> rhythm escalation -> camera proof -> environment response ->
VFX support -> sound transient/tail -> platform compiler -> preflight
```

Do not let style, blur, or VFX hide missing contact or receiver response. Every exchange must alter posture, distance, support, weapon line, injury/state, or environment.

### C. VFX

```text
effect job -> source/owner -> trigger/formation -> material and shape ->
path/spatial layer -> contact/operation -> receiver/environment response ->
peak -> decay/residue -> sound sync -> platform compression
```

Use one dominant effect family per beat. Effects need a visible origin, route, result, and endpoint.

### D. Connected Sequence

```text
sequence objective -> ordered major beats -> accepted observed endpoint ->
current clip job -> current clip endpoint -> continuity audit -> next clip
```

Accepted footage overrides the plan. Do not replay completed beats or leak future beats early. When exact terminal frames differ, bridge with a new functional shot scale or motivated transition rather than pretending to reproduce the old frame.

### E. Review and Rewrite

```text
inspect actual output -> preserve successful layers -> identify the mechanism-level failure ->
change the smallest responsible layer -> rerun preflight
```

Do not convert one surface symptom into a universal blacklist.

## Prompt Delivery Contract

The selected compiler owns field names, order, asset labels, prompt limits and parameter placement. For MiniMax H3 follow `../minimax-h3-prompting/references/official-prompt-protocol.md` only. Preserve literal subtitles or visible copy as required. Do not wrap H3 in the following sections.

For 即梦 SD2 and compatible Seedance surfaces only, default to this order when user instructions and the target protocol allow it.

```text
角色/资产锁定
视觉材质总控
镜头语言总控
事件节拍
声音
正向稳定约束
```

Rules:

- The copyable block contains only current positive facts: what exists, moves, sounds, and remains stable.
- Every concrete noun, style anchor, prop, ability, transition, sound, and camera routine must trace to current instructions, inspected references, accepted continuity, or an approved reusable rule.
- Put platform parameters outside the prompt when the user sets them in the interface.
- Use `{{Image 1}}`, `{{Video 1}}` and `{{Audio 1}}` only when the selected interface accepts them.
- Material and camera layers are mandatory but concise. Events inherit them instead of repeating them.
- Negative diagnostics, old failures, and backstage reasoning stay outside the paste-ready block.

## Quality Gates

Before delivery, verify:

1. current scene and movement path are not contaminated by an older template;
2. identity, form, weapon, scale, and reference roles are explicit enough for the task;
3. each shot adds information, proves contact, proves movement, reveals state, or hands off the next beat;
4. camera position, height, scale, path, and cut trigger are not merely style labels;
5. feet, support, center of mass, cloth drag, weapon mass, recoil, and braking match the action;
6. VFX has source, path, interaction, environment response, decay, and endpoint;
7. material language describes actual surface behavior, controlled highlights, AO/contact occlusion, and stable texture density;
8. sound identifies onset, transient, resonance, space, tail, and silence where relevant;
9. the final prompt has one primary goal and no mutually competing hero events;
10. For a generation-ready prompt or retry, `$ai-video-prompt-preflight` passes. For other stages check only the requested artifact.

## Stop Rule

Stop when the requested production artifact is complete and audited. Do not expand into generation, browser operation, local archive automation, Blender, mocap, editing, or long-term memory unless the host system provides those abilities and the user explicitly asks for them.


