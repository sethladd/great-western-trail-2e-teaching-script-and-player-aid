---
name: "board-game-teaching-script"
description: "Use when asked to write a teaching script, rules teach, or how-to-teach guide for a published board game, optionally for a specific edition and player count."
---

# Board game teaching script

Produce a spoken, payoff-first teaching script for a published board game, verified against the rulebook and enriched with errata and the community's most-asked rules questions. Deliver it as a Docs artifact (fall back to a markdown file if no Docs type is available).

## 1. Pin down scope first

Confirm or infer, and state at the top of the doc:
- Game and **exact edition** (editions often change rules, components and building numbers).
- **Player count** (fees, market sizes, step limits, job/worker counts often scale).
- Expansions, promos and variants: **excluded unless asked**. Say so in the script.
- Whether setup is included (default: skip it if the user says so).

If the request is ambiguous on edition or player count, ask once; otherwise take the most likely reading and say which.

## 2. Primary sources

- Find the edition's actual rulebook text: official PDF first, then a faithful transcription (e.g. RulesPal, 1j1ju PDF mirrors). Also the appendix for cards/buildings.
- Use WebFetch with targeted prompts asking for verbatim quotes of: turn structure, first-turn rules, movement limits, fees by player count, the scoring moment, game-end trigger and final turns, scoring categories, and every Note/Important box.
- Every number (costs, limits, fees, counts by player count) must come from a source. If a value is only printed on a component (a tile, a board), say so and ask the user to read it off their copy. Never fill it from memory.
- **Never invent numbers for examples.** Values printed on game pieces (share prices, card values, breed values, tile costs, track spaces) appear in the script only if confirmed for this edition from a source or read off the user's copy. Don't fill an example with made-up component numbers, even labelled "illustrative" or "numbers made up".
- For a worked example, use in order: (1) the rulebook's own example; (2) arithmetic from rule values only (e.g. fixed payouts, "if you're the only shareholder, you take it all"); (3) a live example taught on the table ("*[Pick a railway on the board.]* Count its paying cities..."), with the numbers read off the real components. If none works, explain the rule without numbers and list the missing values as open questions.

## 3. Mine BoardGameGeek for confusion and errata

BGG blocks automated fetchers and the built-in browser may hit a Cloudflare check. Use the user's Chrome (Claude in Chrome) if available; never solve a CAPTCHA yourself, ask the user.

1. Find the game's BGG id via `https://boardgamegeek.com/geeksearch.php?action=search&objecttype=boardgame&q=<name>` (check the edition: second editions often have their own id).
2. **Files page** (`/boardgame/<id>/<slug>/files`): look for official errata or FAQ files. If none, record that.
3. **Rules forum** (`/boardgame/<id>/<slug>/forums/66`, pages via `?pageid=N`): collect thread titles and ids with JS on the page, e.g.
   `[...new Set([...document.querySelectorAll('a[href*="/thread/"]')].map(a=>[a.textContent.trim(),a.pathname.split('/')[2]]))]`
   (tool output is capped near 1,000 chars: store results on `window` and print slices).
4. Read threads through the article API from the BGG page context:
   `fetch('https://api.geekdo.com/api/articles?threadid=<id>&pageid=1').then(r=>r.json())` → `articles[].body`. Strip quotes and tags.
   Fetch all chosen threads in one JS loop into `window`, then read them in one go: write the combined text into the page (`document.body.innerHTML='<main><article><pre></pre></article></main>'` and set the `<pre>`'s `textContent`) and call `get_page_text`, which isn't capped like JS output. Re-navigate afterwards if you still need the real page.
5. Skip solo-mode, variant and expansion threads unless in scope. Prioritise: threads with many replies or thumbs, "overlooked rules" collections, edition-change threads, threads alleging rulebook errors, and anything about the game clock/end, the scoring moment, and the most fiddly subsystem.
6. Record each finding as question, consensus answer, thread link. Label it community consensus unless a designer/publisher or the rulebook is quoted.
7. Use WebSearch `site:boardgamegeek.com` to find specific threads (e.g. edition changes, errata) faster.
8. Close every tab you opened.

## 4. Plan the teach order

The flow is: goal and theme, then a tour of the table, then how you play.

1. **Goal and theme.** Who the players are in the game's world, what they're trying to do, how you win, where points come from, and **what ends the game**.
2. **What's on the table.** Before any rules, a quick tour: point at each main board area and component pile (map and terrain, key locations, player pieces, supplies, markets, tracks and displays, money) and name it in one line each, saying what it's for in the game's world. Promise detail later ("I'll explain each of these properly in a minute"). No rules, costs or exceptions here. Introduce the game's own names for things so later sections can use them. Each item gets its own stage direction.
3. **How you play,** most important first:
    1. The core thing each player builds or owns (e.g. their deck, herd, shares) and how it's valued.
    2. The scoring moment, where that pays off.
    3. The systems that feed it.
    4. The turn: first turn, movement/action selection, costs and fees at this player count, end of turn.
    5. Actions and buildings (teach icon types, not every tile; point to the appendix).
    6. Workers/markets and other supporting systems.
    7. Side systems (objectives, hazards, tokens).
    8. Game end (trigger, final turns, edge cases) and scoring.
    9. Closing tips and a short recap ending "Who's first?".

Before writing, check for **forward references**: anything used before it's taught. Fix by reordering or a one-line "we'll come back to that".

## 5. Write the script

- Create the Docs artifact first with a pending block per section, then fill one section per call.
- Header: a short how-to-read note, and a timing table (block, what it covers, minutes; target 25 to 30 min for a heavy game).
- Teaching sections are **spoken prose**, first person, conversational, what the teacher actually says. Stage directions on their own line as `*[Point at the job market.]*`. Minimal bullets; no tables in spoken sections (say the 2 or 3 numbers aloud).
- Fold in commonly missed rules at the moment they're taught ("That's the rule people most often get wrong...").
- Examples follow the never-invent-numbers rule in section 2: no made-up values for anything printed on a component.
- **Define board words where they're first used.** The first time the script says a piece is "on", "in", "connected to", "next to" or "reaches" something, say exactly what that means on the board (e.g. "a town is on the line only if a locomotive sits in that very hex; next to it doesn't count"). Don't save the definition for a later section.
- **Say what's allowed, not only what's forbidden.** Where players commonly wonder whether they may do something (branch a line, split points, build for a rival's company), say yes or no out loud, with a stage direction showing it on the board.
- **Say what costs what.** Make clear which actions spend money or other resources and which are free, so players know what their starting resources are for.
- **Show helper tracks and charts with a worked reading.** When teaching a track, grid or chart on the board, read one entry aloud with a stage direction to point at or move the piece, using numbers allowed by the never-invent-numbers rule.
- When editing the doc later, keep stage directions as their own italic line (insert them as markdown blocks); inline text edits turn `*[...]*` into literal asterisks.
- **Give the thematic reason when you can.** Wherever a rule has a story behind it, say why it happens in the game's world, in a sentence: who is paying whom and for what, why terrain costs more, why the bag empties, why a bonus exists ("every place a line reaches sends passengers and goods down it; the railway earns from that traffic and pays it to shareholders as dividends"). Rules:
    - Take the story from the rulebook, its flavour text, the box, or the designer's notes first. Where the sources give none, a light "think of it as…" framing is fine, but never present invented lore as official.
    - The story must never change, soften or contradict the literal rule. State the rule exactly, then the reason (or the reason, then the rule). If a story would mislead anyone about what they can do or what it costs, drop it.
    - Keep it to a clause or a sentence per rule; don't stop the teach for flavour. Skip it where there's no sensible story (pure balancing rules).
- **Plain or thematic language only.** Say things the way a friend at the table would, or in the game's own world ("lay track out to the towns", "the local business that wants the railway"). Avoid abstract or business-speak metaphors ("steer the shares", "dilute", "the tension", "feeds the engine", "runs the clock down", "a weapon") and this skill's own planning words ("hook", "payoff", "engine", "one-breath recap") in anything read aloud, in section headings and in the timing table. Use the game's own terms for its components and actions.

## 6. Reference section (not read aloud)

One section, clearly marked as mid-game reference:
- Errata status (official errata found or not; printing errors).
- Changes from the previous edition (warn veterans).
- Commonly missed rules, grouped by subsystem, as short bold-led bullets.
- "Most-asked questions on BoardGameGeek" table: Question | Answer | Thread link.
- Sources list at the end (rulebook, transcription, each BGG thread or forum used).

## 7. Adversarial review

After drafting, review the doc against the primary sources as a skeptical outsider (or a separate agent if available):
- Re-verify every number and every "only / never / always / must" claim.
- Trace every number in every example to a source, the rules, or the user's copy. Remove or replace any you can't trace, and any example marked "illustrative" or "made up".
- Read every spoken line, heading and timing-table row for wording: replace any abstract metaphor or jargon with plain words or the game's theme.
- For each rule taught, ask "why does this happen in the game's world?" Add the reason where one fits, and check that no thematic line changes or contradicts the literal rule.
- **First-timer pass:** reread the script as a new player sitting at the table looking at the components. At each paragraph, list the questions they would ask (what does this word mean on the board? am I allowed to…? what does this cost? how do I read that chart?). Answer each in the script at that point, or confirm it's answered there already. Ignore questions that are only strategy guesses.
- Check the table tour: every main board area and component pile used later is pointed at in it, and it contains no rules.
- Look for missing rules (first turn, mandatory rewards, reshuffle timing, end-game edge cases, market exhaustion).
- Look for out-of-order teaching.
- Report findings to the user (inaccurate / left out / out of order / still unconfirmed), then apply fixes.

## 8. Close open questions with the user

List anything still unverified (especially values printed only on components). Ask the user to read them off their copy or paste a source. If a source is on a site you can't reach (e.g. Reddit), ask them to paste the text. Update the doc when they answer.

## Hand-off

One line with the doc link, plus any open questions. Don't recap the doc.