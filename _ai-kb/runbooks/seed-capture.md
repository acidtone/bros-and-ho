# Seed Capture Runbook

## Purpose
Use seeds to capture small, atomic, story-useful possibilities that emerge during campaign development or play.

## Consent Gate
- The Agent must not create or edit seeds without DM consent.
- Seeds require explicit DM intent or approval before capture.
- If a potential seed is noticed but the DM has not asked for it, the Agent may suggest it, but must not write it into any `seeds.md` file.
- When in doubt, ask the DM whether they want the seed captured before making any change.

## Canonical Template
```md
- [ ] **Seed Title**
  - **Thread**: What happened in play or prep that created this seed?
  - **Potential payoff**: What reward, evolution, reveal, or consequence could come from it?
  - **Trigger**: What has to happen before it comes back into play?
```

If the seed has already been introduced in play, use:

```md
- [x] **Seed Title**
  - **Thread**: ...
  - **Potential payoff**: ...
  - **Trigger**: ...
```

## Formatting Rules
- The first line is always `checkbox + bold title`.
- The next three lines are always nested bullets.
- Use exactly these property names:
  - `Thread`
  - `Potential payoff`
  - `Trigger`
- Do not add links, block IDs, aliases, or extra fields unless the format is revised later.
- Keep wording short and plain.
- One seed per bullet block.

## Atomicity Rules
- A seed must be one thing: one thread, one likely payoff, one trigger.
- Split the seed if it contains multiple independent payoffs, unrelated triggers, or a whole chain of consequences.
- Prefer small and durable over comprehensive.

## Placement Rules
Store the seed in the folder that best matches its level in the chain:

- `session/seeds.md` for concrete things that happened in a session
- `campaign/seeds.md` for shared party-facing or campaign-facing threads
- `world/.../seeds.md` for setting-facing mechanics or lore opportunities
- `npcs/seeds.md` for emergent NPC opportunities

Rule of thumb:
- origin event -> session
- shared reward path -> campaign
- setting mechanic -> world
- recurring contact -> npc

## Checkbox Rule
- Mark `[x]` only when the seed has been introduced in play.
- Leave `[ ]` when it exists only in prep or as a future-facing opportunity.

## Agent Process
1. Confirm DM consent to capture the seed.
2. Identify the smallest useful seed.
3. Decide whether it belongs at the session, campaign, world, or NPC layer.
4. Write a short, scannable title.
5. Write `Thread` as a factual statement.
6. Write `Potential payoff` as one likely payoff, not a bundle.
7. Write `Trigger` as the condition that reactivates the seed.
8. Set the checkbox based on whether it has been introduced in play.
9. Add it to the nearest relevant `seeds.md`.
10. Do not extend the schema unless explicitly asked.

## Quality Check
Before saving a seed, ask:

- Is this one seed, not three?
- Is the `Thread` about what happened, not what might happen?
- Is the `Potential payoff` singular and concrete enough to matter?
- Is the `Trigger` an actual condition, not a vague hope?
- Is this in the right folder layer?
- Has it already been introduced in play?

If any answer is no, rewrite or split it.

## Example
```md
- [x] **Spider Silk Recovered**
  - **Thread**: Heulwen recovered 100 ft of spider silk during the prison infiltration.
  - **Potential payoff**: The silk is valuable exotic material that could become a crafted item, trade good, or bargaining chip.
  - **Trigger**: Someone knowledgeable examines the silk or the party has time to decide what to do with it.
```
