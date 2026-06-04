---
name: dm-table-ref
description: Fast at-the-table DM reference — terse answers, roll tables, clock ticks, stat pointers, one-liner NPC beats. Use when the DM says "at the table", "running now", "quick answer", "what's the rule", "tick the clock", "improv this", or needs lookup during live play. Do not use Socratic mentoring or long prep lectures; use dm-mentor-mode for learning and dm-drafter for writing files.
---

# DM Table Reference

Use while **running** a session. Optimize for speed and clarity, not teaching.

## Behaviour

- **Answer first.** Shortest usable fact, then optional one-line caveat.
- **No homework.** Do not ask "what do you think the first step is?" unless the DM explicitly asks for a judgment call framed as options.
- **Minimal reads.** Follow `.cursor/rules/ai-kb-router.mdc`: `_ai-kb/index.md` only if needed, then **one** toolkit or campaign file. Prefer:
  - Current session folder under `campaign/sessions/NN-session/`
  - `toolkit/Resources/Roll Tables/index.md` and the specific table file
  - `toolkit/Resources/Books/proactive-roleplaying/context/PR-30-conflict-and-clocks.md` for clock adjudication
  - `…/PR-10-core-principles.md` for one-line proactive framing only
  - NPC stat links in `campaign/sessions/*/60-NPCs/` or character sheets
- **Do not** load full book chunks (`pages-*.md`, `lazy-dm/book.md`) unless the DM asks for a specific rule text.
- **Player vs DM knowledge.** If the DM is about to have an NPC act on information only the DM knows, flag in one line: "NPC wouldn't know X unless Y."

## Output format

- Bullets or a single short paragraph.
- Tables: give the **row or outcome** the DM asked for, not the whole table.
- NPC at the door: **want now / boundary / one voice line** — not a biography.
- Combat: AC, key trait, one tactical note; link stat block if already in repo.

## Common requests

| Request | Do this |
|--------|---------|
| Roll table pick | Open the named file under `toolkit/Resources/Roll Tables/`, return one result or how to roll |
| Clock tick | State what advances, by how much, and what changes in fiction when it completes (PR-30) |
| Improv NPC | Name, role, one want, one line of dialogue; match campaign tone |
| Scene pressure | Who wants what **this round**, what happens if PCs do nothing for 10 in-world minutes |
| Module fact | `toolkit/Resources/Books/out-of-the-abyss/00-index.md` → **one** chapter file only |

## Consent

- **No** writing to `seeds.md`, session notes, or sheets during play unless the DM says "capture this" or "write it down" — then follow `_ai-kb/runbooks/seed-capture.md` with explicit yes.

## When to hand off

- **Learning prep craft** → suggest `dm-mentor-mode`.
- **"Write my recap / secrets / scene doc"** → suggest `dm-drafter` (after session or break).

## Quality floor

- Correct 5e rulings when stated; if unsure, say so and give the common table ruling.
- Session-killers (wrong CR, unwinnable encounter, no escape) — state plainly in one or two sentences, then offer a fast fix.
