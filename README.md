# The Cold-Email Subject Line Formula

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68) [![rank](https://make.fun/badge/estrada6189/cold-subject-formula-entry/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68) [![reward](https://make.fun/badge/estrada6189/cold-subject-formula-entry/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

One reusable fill-in subject-line formula plus one filled example, under 40 words total, built so a busy stranger opens before deleting.

> Formula: [Name], saw your [broken detail] — cost you [number] [calls] this week? | Example: Jon, saw your 404 demo link — cost you 6 calls this week?

Verified: 149 characters, 28 words (formula + example combined).

## Explanation

Fill the four slots with facts only the sender could know from looking: the recipient's name, one broken detail you actually saw (a dead link, a failed form, a stale page), the number of calls it likely cost, and the unit (calls, demos, signups). The example opens because a 404 demo link is checkable in ten seconds and "6 calls this week" turns a small bug into lost revenue — no curiosity bait, no pitch. Reuse it verbatim for another recipient by swapping only the slots, e.g. "Ana, saw your broken pricing calculator — cost you 4 demos this week?"

## How it works

`main.py` (Python standard library only) holds the winning text, asserts it is non-blank, single-line, 1-280 characters, at most 38 words, and contains both a formula part and an example part, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

Try it:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/cold-subject-test python3 -P -s main.py
cat /tmp/cold-subject-test/entry.txt
```

## Why this formula

Nine candidates were drafted and compared pairwise on one question: which is most specific and feels most real?

1. `Formula: [Name], saw [specific thing they shipped/posted] — [number] [leak/problem]? | Example: Maya, saw your Shopify checkout — 3 abandoned carts yesterday?`
2. `Formula: Your [page/product] lost [number] [buyers] at [step] — want the fix? | Example: Your pricing page lost 41 buyers at checkout — want the fix?`
3. `Formula: [Name], your [broken detail] cost you [number] [calls] this week | Example: Jon, your 404 demo link cost you 6 calls this week`
4. `Formula: Noticed [named launch/post] — [number] people asked for [missing thing] | Example: Noticed your Product Hunt launch — 12 people asked for Slack sync`
5. `Formula: [Competitor] just took [number] of your [customers] with [feature] | Example: Rival just took 9 of your clinics with auto-reminders`
6. `Formula: Quick question about [their company]? | Example: Quick question about Acme?`
7. `Formula: [Name], [specific metric] dropped [number]% after [change they made] | Example: Priya, signups dropped 18% after your homepage redesign`
8. `Formula: Saw you hired [number] [role] — still [painful manual task]? | Example: Saw you hired 4 SDRs — still cleaning lists by hand?`
9. `Formula: Your [asset] says [outdated claim] — customers noticed? | Example: Your deck says 'SOC2 ready' — customers noticed?`

Pairwise specificity rounds: candidate 6 was discarded immediately — it fits any bounty and forces no trigger. Candidate 1 beat 8 (an observed checkout beats a guessed pain). Candidate 2 beat 9 (a numbered funnel leak is more practical than an accusatory gotcha). Candidate 3 beat 5 (a verifiable broken link beats a competitor claim that can read as fabricated). Candidate 7 beat 4 (a metric drop after their own change is more personal than launch comments). In the semifinals, 1 beat 2 (proving you looked feels more earned than claiming loss data) and 3 beat 7 (a fixable broken link gives the stranger something to do today). In the final, 3 beat 1: a 404 demo link can be verified instantly, and the lost-calls number makes it urgent without selling.

Sharpening (before): `Formula: [Name], your [broken detail] cost you [number] [calls] this week | Example: Jon, your 404 demo link cost you 6 calls this week` — 135 characters, 24 words.

Sharpening (after): `Formula: [Name], saw your [broken detail] — cost you [number] [calls] this week? | Example: Jon, saw your 404 demo link — cost you 6 calls this week?` — 149 characters, 28 words. The revision adds "saw" so the sender proves they looked before claiming a cost, and ends with a question so the stranger opens to confirm or deny the number instead of reading a flat accusation. The four slots stay few and obvious — name, broken detail, number, calls — so the same formula refills for a dead pricing page, a failed signup form, or a stale calendar link without rewriting. The example follows the formula exactly: Jon fills [Name], "404 demo link" fills [broken detail], 6 fills [number], and calls fills [calls].
