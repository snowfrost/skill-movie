# MiniMax H3 official prompt protocol

Use this file as the authoritative **model-facing serialization contract**. It is a concise operational adaptation of MiniMax's official `h3-prompt-writing` Skill, checked at repository commit `093f3129a3f7bd27c74928b1cd31a54fbdebe057` on 2026-08-06.

Sources:

- <https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/SKILL.md>
- <https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt>
- <https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/ref-en.txt>

If a later official version changes field names, order, labels, or timing notation, re-verify the source and update this protocol before changing locally validated design guidance.

## 1. Select exactly one input mode

| Mode | Use when | Required model-facing structure |
| --- | --- | --- |
| `T2VA` | Text alone defines the audiovisual timeline | Three core fields |
| `I2VA` | One image is the actual first frame at 0.00 seconds | First-frame instruction, blank line, three core fields |
| `FL2VA` | Two images define the first and last frames | Alignment instruction, blank line, three core fields |
| `L2VA` | One image is the target last frame | Last-frame instruction, blank line, three core fields |
| `Ref2VA` | Images, videos, or audio provide reusable subjects, concrete frames, source-video structure, or audio relationships | Six full-reference fields |

Do not combine the base three-field schema with the full-reference six-field schema. A supplied image does not automatically require `Ref2VA`: use `I2VA`, `FL2VA`, or `L2VA` when the image's primary job is a concrete first or last frame. Use `Ref2VA` when the task needs labeled reference relationships across subjects, pictures, videos, or audio.

## 2. Base modes: exact field contract

Write the fields in English and in this order:

```text
integrated_multimodal_description: [Shot 1] ...

overall_soundscape: ...

non_diegetic_music: ...
```

Preserve dialogue, lyrics, and visibly rendered scene text in their original language.

### T2VA

Start directly with `integrated_multimodal_description`. Build the full visual and audible timeline from the brief.

### I2VA

The first line must be exactly:

```text
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.
```

Insert one blank line, then the three core fields. `<Picture 1>` is the actual first frame of `[Shot 1]`. Establish its style, composition, subjects, scene anchors, identity, clothing, colors, objects, and spatial relations before developing forward.

### FL2VA

The first line uses this exact pattern:

```text
How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot N) aligns with the S.SS-second mark of the target video.
```

Replace `N` with the actual final-shot number and `S.SS` with the effective duration formatted to exactly two decimal places. Insert one blank line, then the three core fields. Describe a continuous causal path from Picture 1 to Picture 2. Prefer a single continuous shot unless the brief explicitly requires cuts.

### L2VA

The first line uses this exact pattern:

```text
How the reference pictures align with the target video — <Picture 1> (from [Shot N]) aligns with the S.SS-second mark of the target video.
```

Replace `N` with the actual final-shot number and `S.SS` with the effective duration formatted to exactly two decimal places. Insert one blank line, then the three core fields. Infer a plausible earlier state, make the transition explicit, and converge gradually on the supplied last-frame composition, subject state, lighting, and object arrangement.

## 3. Shared shot, camera, text, and audio syntax

- `[Shot 1]` has no timestamp. Establish the overall style and opening composition there.
- Every later shot begins with a strictly increasing cut time inside the requested duration: `[Shot 2] At 00:03.500, the camera cuts to ...`.
- A cut must add information about subject, space, state, viewpoint, or time. Use camera motion instead of a cut for a small distance or angle change.
- Write camera movement naturally inside the shot. Specify motion type, amplitude, and speed only when they change the intended result, for example: `The camera pushes in with small amplitude at slow speed ...`.
- Assign stable `(S1)`, `(S2)`, and subsequent IDs only to actual vocal sources. Keep each ID stable across shots.
- Dialogue and lyrics use `<d>[Language] exact original words</d>`. Keep delivery and speaker description outside `<d>`.
- Visible text uses English double quotation marks and preserves the original text and punctuation.
- `integrated_multimodal_description` owns the playback-order visuals, actions, cuts, dialogue, singing, and synchronized diegetic sound.
- `overall_soundscape` is one paragraph of 1–4 English sentences covering ambience, physical sounds, and non-verbal human sounds. Do not repeat dialogue or singing. Use `N/A` only when complete silence is explicitly requested.
- `non_diegetic_music` is 1–3 English sentences describing audience-only score through instrumentation, tempo/rhythm, and dynamic development. Use `N/A` when no audience-only music exists.

## 4. Ref2VA: exact six-field contract

Write all six sections in English and in this order:

```text
subject_definitions:
...

summary:
...

retention_analysis:
...

detailed_description:
...

overall_soundscape:
...

non_diegetic_music:
...
```

Preserve dialogue, lyrics, and visible scene text in their original language.

### Reference labels

Use stable labels across every section:

- `<Subject N>`: reusable visible content such as a person, object, environment, costume, interface, style, action, expression, or effect.
- `<Picture N>`: the image itself when it is a concrete first frame, keyframe, last frame, edited keyframe, composition anchor, or storyboard reference.
- `<Video N>`: a whole-video source used for editing, continuation, camera/cut rhythm, or temporal structure.
- `<Audio N>`: a copied or referenced audio signal, including soundtrack, voice timbre, delivery, beat, or sound texture.

If an image only defines a character, object, environment, costume, or style, cite `<Picture N>` inside the matching `<Subject N>` definition instead of creating an unnecessary standalone picture entry. A subject may combine roles from several assets; state what each asset contributes.

`<Video N>` and `<Audio N>` are numbered independently. A video file does not create an `<Audio N>` unless its audio track has an explicit target role.

### `summary`

Begin with one square-bracketed task-type prefix. Combine applicable types with ` + ` and do not repeat them:

- `keyframe completion`
- `reference generation`
- `video editing`
- `video continuation`
- `audio reuse`
- `audio reference`

Then summarize the target video and its main reference relationships in one short paragraph. Introduce no new labels here.

### `retention_analysis`

Give each defined reference label one line. Use only the official fixed markers that match the label's role.

Visible content markers for `<Subject N>`, `<Picture N>`, and `<Video N>`:

```text
fully_preserved
partially_preserved
attribute_transfer
weak_reference
```

Audio markers for `<Audio N>`:

```text
fully_copy
partially_copy
reference
weak_reference
```

Describe fidelity only within the role defined in `subject_definitions`. Newly added target actions or backgrounds are not automatically reference losses.

### `detailed_description`

Establish the overall style in one or two English sentences before `[Shot 1]`, then describe the target video in playback order. For each shot, make composition, subject appearance and position, environment and lighting, action/state changes, camera motion, current sound, and the point where references take effect explicit.

Use the same shot, timing, camera, speaker, dialogue, and visible-text syntax as the base modes. Insert reference labels naturally where their roles apply. For ordinary generation tasks, the official guide recommends approximately 350–500 English words; dialogue density and source-edit complexity take priority over mechanically reaching a word count.

When an `<Audio N>` maps to a physical target speaker, reuse that speaker's stable `(Sx)` ID. Copy or reference audio only according to its declared role. Exact reused or explicitly reperformed verbal content stays inside `<d>`; timbre-only or delivery-only reference does not import the source words.

## 5. Compiler acceptance checks

A model-facing prompt passes the official protocol only when:

1. exactly one input mode is selected;
2. the mode's required first-line instruction is present or correctly omitted;
3. field names and field order exactly match the selected schema;
4. rewrite prose is English except for original-language dialogue, lyrics, and visible text;
5. `[Shot N]`, timestamps, `(Sx)`, `<d>`, and reference labels are syntactically consistent;
6. all cut and keyframe times fit the effective duration;
7. every Ref2VA label is defined before reuse and receives one compatible retention line;
8. soundscape, diegetic sound, dialogue, and non-diegetic music stay in their correct layers;
9. the final output contains no backstage design headings, route notes, evidence labels, citations, or unresolved placeholders.
