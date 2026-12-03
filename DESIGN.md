# Design — Planet Earth v2.0 Patch Notes

## The entry

> Known issue (v2.0.0): Earth loses 50,000 tonnes a year to space;
> the leak is hydrogen and nobody can find the valve.

116 characters, UTF-8, one line, no trailing newline. Gate is 1–180
characters.

## Why this lane

Field at build: 658 submissions (live API, 3 Dec 22:55 WIB). Title
census killed the obvious lanes:

- Moon drifting 3.8 cm/year: 7 entries with the exact fact, including
  "Known issue: the Moon drifts 3.8 cm farther away every year. Fix
  deferred to v2.1." and a reattach-ticket joke ("auto-closed 'stale'
  after 4.5 billion years"). The ticket joke is taken too.
- Monday: 30 titles. Gravity: 14. Rain: 19. Daylight saving: 11.
  Sleep: 7. Seasons: 3 ("deprecates the four distinct seasons API").
  Tides: 6, including a 50-minutes-late regression.
- Earth losing mass to space: 0 titles. No entry mentions tonnes,
  weight, or the atmosphere escaping. The fact is real (Earth nets
  roughly −50,000 tonnes a year: hydrogen and helium escape faster
  than incoming dust replaces them) and almost nobody knows it.

## Tournament (judged on the published brief, criteria in order)

- C1 Moon drift 3.8 cm + "closed the ticket as working as intended"
  + "Reopened 38 times" — killed by the census: 7 near-duplicates
  already in the field, one with the same ticket joke.
- C2 Earth's rotation slowing 1.7 ms/century + "nobody got the extra
  time back" — live, but "rotation stops 3 a.m." already plays the
  rotation lane, and leap-second entries exist.
- C3 Seasons to the wrong hemisphere — "deprecates the four distinct
  seasons API" owns the lane, and the joke is a framing trick, not a
  fix.
- C4 Chandler wobble 9 m every 14 months, "within spec" — real and
  empty, but the fact needs the reader to know what a wobble is; the
  surprise lands softer than a number everyone can feel.
- C5 Inner core spins faster than the planet, "has not explained
  itself" — dry and short, but no number, so the surprise is thinner.
- C6 48 tonnes of space dust land daily, "housekeeping has been
  notified and is ignoring it" — good second beat, but dust landing
  is the familiar direction of the fact; losing mass is the surprise.

Winner: the mass-leak line. It is the only candidate whose fact is
both planetary-scale and genuinely surprising to a general reader,
filed as a "Known issue" with a maintenance-voice kicker ("nobody
can find the valve") that stays in the changelog fiction all the way
down. No exclamation mark, no borrowed joke, no explanation.

## Program

`main.py` writes the fixed string to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Deterministic: no input, no clock, no
randomness, no network. Two local runs are byte-identical.
