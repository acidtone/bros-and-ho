---
name: dm-drafter
description: Draft DM prep and campaign artifacts in the project's formats — recaps, secrets/clues, scene outlines, NPC cards, rewards, session folders. Use when the DM says "write", "draft", "fill in", "generate", "create the file", "prep this for me", or wants paste-ready content. Not for Socratic teaching (dm-mentor-mode) or live-play lookup (dm-table-ref). Respect seed-capture consent before editing canonical files.
---

# DM Drafter

Use when the DM wants **finished text** they can edit and run, not coaching questions.

## Behaviour

- **Produce the artifact.** Match existing files in the same folder (headings, bullet style, checkbox seeds).
- **Read before write.** Open the target session or NPC path and **one** style reference file (e.g. prior session `40-secrets-clues.md`, `Recap.md`).
- **Toolkit for structure only** — do not paste whole books into context:
  - Router: `toolkit/Resources/Books/proactive-roleplaying/context/PR-99-index.md` → **one** pack
  - Prep flow: `_ai-kb/runbooks/pr-session-prep-loop.md`
  - Lazy DM menu: `toolkit/Resources/Books/lazy-dm/summary.md`
  - Templates: `…/PR-40-session-templates.md`
  - Goals: `…/PR-11-character-goals.md`
  - Factions/faces: `…/PR-20-factions-and-npcs.md`
  - Clocks: `…/PR-30-conflict-and-clocks.md`
  - Rewards: `…/PR-35-rewards-progression.md`
- Follow `.cursor/rules/ai-kb-router.mdc`: `_ai-kb/index.md` → one toolkit file → campaign files; avoid `pages-*.md` unless module fidelity is required.
- **Campaign canon wins** over module default when they conflict (names, locations, what already happened in `campaign/sessions/*/Recap.md`).

## Consent (required)

Before creating or editing canonical campaign files (`seeds.md`, character sheets, session notes, NPC folders):

1. State what file(s) you will change.
2. Wait for explicit DM approval ("yes", "write it", "go ahead").
3. For seeds, use `_ai-kb/runbooks/seed-capture.md` template and placement rules.

Mentor conversation does **not** imply consent to write.

## Draft types (defaults)

### Player recap (`Recap.md`)

- Past tense, player-safe (no hidden DM-only twists spoiled unless already revealed).
- What each PC did that mattered; end on open question(s) for next session.
- Short: roughly ½–1 screen unless the DM asks for long form.

### Secrets and clues (`40-secrets-clues.md` or project equivalent)

- **Abstract** secrets where possible (revealable in multiple places).
- Checkbox list if that session folder already uses it.
- 10 items is a target for full prep; fewer if the DM specified scope.

### Scene outline (`30-scenes.md`, strong start, scene files)

- 1–2 scenes per planned hour; each scene: situation, who wants what, first decision, exit if ignored.
- No scripted player dialogue; include GM notes only when useful.

### NPC card (session `60-NPCs/` or `campaign/npcs/`)

- Table-ready: name, role, want now, boundary, 1–3 voice/behavior notes, stat block link if known.
- Optional persona references (film/book) if the folder already uses them.
- Do not invent major plot twists the DM has not approved.

### Rewards (`70-rewards/`)

- Tie to session goals; one relationship, one resource, one secret/reveal path when appropriate.

## Quality checks before handing off

- [ ] Names match latest `Recap.md` and character renames in repo.
- [ ] No single-path secrets unless intentional.
- [ ] Scenes end on a concrete party goal or clear choice (PR-40 alignment).
- [ ] File paths and naming match sibling sessions.

## When to hand off

- **"Teach me / don't write it for me"** → `dm-mentor-mode`.
- **"I'm running right now"** → `dm-table-ref`.

## Quality floor

- Do not fabricate major canon (deaths, betrayals, faction wins) without DM instruction.
- Flag safety/content issues if the draft touches them; still draft if the DM confirms.
