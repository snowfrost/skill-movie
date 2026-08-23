# H3 guided task recipes

Read only the lane selected in the H3 Design Card. These are design presets, not model-facing templates. Upstream film owners still control story, camera, material, VFX, sound, and continuity. After planning, serialize the selected T2VA, I2VA, FL2VA, L2VA, or Ref2VA mode through [official-prompt-protocol.md](official-prompt-protocol.md).

## 1. Typography, titles, credits, animated posters

Guide toward:

- the exact short copy set and its reading order;
- one hierarchy system: primary title, secondary line, numeric/time code;
- one recurring carrier such as a line, beam, paper edge, route, cursor, slit, or aperture;
- one material family per major card and one fully exposed reading moment;
- an active final lockup rather than an early static poster.

Recommend independent cards or post-composited copy when order and spelling are delivery-critical. A multi-panel atlas may own style and layout vocabulary, but not a deterministic timeline.

Starting density for 15 seconds:

- 7–9 short isolated cards: normal high-density range;
- 10–11: deliberate stress range with one local job per card;
- rich character/material nodes: reduce to 7–8;
- long subordinate data, dialogue, UI logic, and exact credits reduce the count further.

Acceptance: correct glyphs, full unobstructed exposure, intended hierarchy, carrier continuity, and final motion are reviewed separately.

## 2. Pure motion, VFX, material change, and transitions

Guide toward one attributable carrier through one chain of state changes. Choose whether the carrier's protected invariant is color, silhouette, direction, pulse, or material boundary; rank one as primary.

Blueprint:

```text
trigger -> state A -> causal handoff -> state B -> scale/material escalation -> resolved active state
```

Prefer a few strong material states over many simultaneous sub-effects. When exact material identity matters, give each state a visible boundary and compatible ending motion. Review visible state count, material fidelity, and editorial block count separately because H3 may fuse several planned nodes into one continuous transition.

## 3. Product and e-commerce film

First decide which proof the film sells:

- industrial form/material;
- one or two functions;
- packaging/opening;
- macro structure;
- real-world application.

Recommended chain:

```text
identity -> material discovery -> function occurs -> optional macro breakdown -> intact hero -> use result
```

Use a product keyframe for exterior geometry and label copy. Use a CAD/exploded diagram or structure board when internal order and function are factual. Without structural reference, limit breakdown to three or four macro modules and avoid detailed engineering claims.

Industrial-design graphics work best when each line is anchored to a real edge, part, motion, or result and follows `appear -> prove -> retract`. Keep structure lines, active-function color, and naming text as separate hierarchy roles.

When moving from breakdown to application, first restore the complete closed product, establish it briefly, then let the intact exterior motivate a cut or occlusion into use. Judge product identity, label accuracy, callout semantics, assembly logic, application proof, and material response separately.

## 4. UI and interface motion

First ask or infer whether the user wants:

- a polished visual prototype; or
- a logically exact interaction demonstration.

For visual prototypes, H3 may own shared-element expansion, layout hierarchy, cards, cover art, parallax, and aesthetic transitions. For exact interaction, supply before/after states or a screen recording.

If one approved UI still is the actual opening frame, use I2VA. If separate images define several interface states or a screen recording owns interaction timing, use Ref2VA and label each asset only for its declared role.

Each beat follows:

```text
input gesture -> one state mutation -> visible confirmation -> next input
```

Keep mutually exclusive controls, cursor identity, counters, and active/inactive states reference-owned. Acceptance separates visual polish from functional correctness.

## 5. Character, game showcase, and menu package

MiniMax's official co-op game intro recipe uses a useful staged workflow: choose the style and identity anchors, generate one menu still for approval, wait for approval, then rebuild the characters, UI copy, and event timing for the video. Treat this as a task recipe rather than a universal H3 rule: <https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/co-op-game-intro-generator/SKILL.cn.md>.

When the approved still is the actual opening frame, compile the final video prompt as I2VA. Use Ref2VA instead only when additional images, video, or audio require persistent labeled roles beyond the first-frame anchor.

Choose one primary purpose:

- reveal identity;
- prove outfit/weapon/equipment;
- demonstrate one signature skill;
- finish on a selection or profile card.

Recommended 15-second structure uses 7–8 rich nodes:

```text
identity -> costume/material -> weapon -> selected equipment -> signature motion -> graphic transition -> final selection state
```

Use one recurring graphic carrier as divider, cursor, weapon energy, route, or frame edge. Keep short primary labels exact; treat dense stats as visual texture unless independently addressable. Preserve subtle motion in the final card.

## 6. MV, trailer, TV opening, and film-title package

H3 is strongest here as packaging, not as a substitute for long performance choreography.

Choose:

- one protagonist/performer or one recurring object;
- one stable world or stage;
- one recurring graphic carrier;
- one live-action/graphic/material state chain;
- a small number of exact lyric/title/event cards.

For greater camera variety, distinguish **cut roles** from **in-shot travel**. Ask for a few meaningfully different shot functions and specify sustained travel only where it carries information. Exact sung words use supplied audio or post verification; on-screen lyric correctness does not prove vocal intelligibility.

## 7. Reference-driven multimodal edit or V2V

Treat this as officially supported but not yet validated by the documented local test set until a returned output is inspected.

Use Ref2VA for this lane. Distinguish `video editing`, `video continuation`, `reference generation`, `audio reuse`, and `audio reference` in the official `summary`; do not infer editing or audio reuse merely from the presence of a video file.

Allocate one owner per reference:

- source video: motion/action/camera/edit rhythm;
- identity image: character or product;
- style frame: palette/material/layout;
- audio: timing/voice/music.

Text states only the intended deltas and protected invariants. Do not make two references co-own the same property. After generation, verify which reference actually controlled motion, identity, style, and sound before promoting a rule.

## 8. Dense action or multi-actor combat

Recommend an action-first model. If H3 must be used, require a motion-reference video as action/rhythm owner and keep the H3 prompt to identity, environment, effect ownership, concise deltas, sound, and endpoint.

Do not trade the missing motion reference for more choreography prose. If the user still chooses prose-only H3, reduce the scene to one decisive action state change rather than a coupled exchange.
