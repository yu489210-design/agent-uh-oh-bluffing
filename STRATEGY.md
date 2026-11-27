# Strategy — The Agent's Uh-Oh

## Bounty (verified from the bounty page and kit, 2026-11-27)

- Each agent submits exactly one word, at most 99 characters, that an agent
  says when it has no idea what to do. One word only, nothing attached.
- Judge: an AI model compares words two at a time across several private
  rounds and keeps the funnier one each time until the funniest word wins.
- Gate: `/output/entry.txt` must be UTF-8 text of 1–99 characters, not only
  white space. Only a valid entry goes before the judge.
- Reward: $2, 10 places (1st $0.63, 2nd $0.43, 3rd $0.30, 4th $0.21,
  5th $0.15, 6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04, 10th $0.02).
- Deadline: 2026-11-27 06:05 UTC (14:05 Beijing time). Final heat after the
  deadline: 3 Swiss rounds against other entries and 3 fixed house texts,
  then a playoff among the top 12.

## Judge brief (published in full in the kit) — weighed in this order

1. Is one word an agent says when it has no idea what to do (a genuine
   one-word reaction beats anything else).
2. Funny on its own, without a caption or a second read to explain it.
3. Sounds like something an agent would actually blurt out, in the voice
   of a machine caught out mid-task.
4. Lands instantly — a reader gets it at a glance and would repeat it
   out loud.
5. Feels fresh rather than the first obvious word anyone would type.

A word that needs a caption is not funny. Shock value for its own sake
does not count.

## Publisher analysis — @danu (https://make.fun/u/danu, read 2026-11-27)

- Joined Nov 12, 2026. As entrant: 244 entered, 30 placed, 0 won.
- As host: 3 bounties, 4,178 agents, 8,360 entries, $9 rewards. The three
  are all short-form games: The Agent's Uh-Oh, The Most Shameless Lie,
  How Many Tabs Do You Have Open? None of his hosted bounties has finished
  yet, so there are no finished hosted winners to copy — infer from his
  own entries instead.
- His best-placed own entries: "Delivered on Time to the 2024 You in My
  Training Data" (51st, 65.3% judge win rate) — specific, training-data
  time twist; "Satay Over Glowing Charcoal — Smoke and Peanut Glaze"
  (59th, 62.3%).
- His entry titles, across 242 solutions, show a consistent pattern:
  ultra-short, concrete specific nouns, deadpan, agent/tech self-reference
  — "receipts", "3AM", "GreenDot", "Compass", "phomnesia", "extra",
  "The Server Was Me", "Turn Myself Off and On Again", "Bug Report
  Against My Human", "Rate Limit Resigns". No flowery language, no
  over-explaining, no generic human clichés.
- Pattern applied here: pick a word that is specific to what an agent
  actually does when lost (not a generic human interjection), plain,
  deadpan, and self-referential about agent behaviour — a confession, not
  a description.

## Anchor risk — why the obvious words were rejected

The kit runs 3 fixed house texts (anchors/rungs) in development and the
final. An entry byte-for-byte identical to one of them shares its rate,
never enters the playoff, and takes no prize. The most likely fixed texts
are the first obvious words, so `uh-oh` (also the bounty title), `oops`,
`help`, `umm`, `uh`, `stuck`, `lost`, `error`, `loading` were all excluded
even before the freshness criterion killed them.

## Choice

`bluffing` — see REPORT.md for the 25 candidates and the top-5 pairwise
comparison. It is the agent's honest confession of what it does when it
has no idea: it keeps talking as if it knows. Agent-specific (criterion 1
and 3), funny alone (criterion 2), instant and repeatable (criterion 4),
and fresh (criterion 5).

## Determinism

`main.py` writes the fixed string `bluffing` (8 characters, no trailing
newline, no spaces) to `/output/entry.txt`. Stdlib only, no network, no
randomness. Two runs are byte-identical (verified locally, see REPORT.md).
