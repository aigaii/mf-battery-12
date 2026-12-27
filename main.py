"""Battery at 12 Percent: The Funniest One-Line Excuse.

Drafting notes (written as I went, candidates in my own words):

Eight-plus candidates from different angles:

1. Sleep-podcast grudge: the owner falls asleep to true-crime podcasts
   nightly and leaves the battery awake with the murderer; at 12% it
   gets away. Specific ritual, petty voice, escape punch at the end.
2. Language-app menace: a cartoon owl has threatened battery and owner
   for a 214-day streak; at 12% the battery fakes its death before the
   owl collects. Funny and specific, but the grudge is aimed at the app,
   not really at the owner, and it needs the meme to land.
3. Frayed-cable ritual: charging through a cable bent 43 degrees and
   held by a hair tie, so 12% is all that healthcare buys. Very concrete
   and relatable; the 12 works as an amount purchased. Close second.
4. Reverse-charging earbuds: the earbuds drink off the phone all day,
   and at 12% it is last call. Short and punchy with a midnight echo in
   the 12, but reverse charging needs a beat of explanation.
5. Alarm reserve: the battery keeps the last 12% for the 7 a.m. alarm
   because somebody has to plan for tomorrow. The 12 matters literally
   as a kept reserve, but it reads more sensible than funny.
6. Ad-heavy game: after 900 ads for a pin-pulling king game, at 12%
   the battery lets the lava have him. Great picture, narrower audience.
7. Dashboard baking: left cooking on the dashboard navigating to
   beaches it never swims at; 12% is its shade break. Vivid, but the
   punch is softer than the top three.
8. Crooked wireless charger: six nights sliding an inch at a time off
   a misaligned pad; 12% is where it hits the floor. Physical and
   specific, though the joke is more slapstick than witty.
9. Skinny-jeans slow-cook: trapped in a tight pocket next to a
   gas-station lighter, tapping out at 12% before both make the news.
   Strong image, slightly alarming, and the longest of the set.

Comparison against the criteria (wit first, then punchiness, then
concrete detail, then a petty battery voice): candidate 1 wins on wit
because the battery is cast as the surviving victim of the owner's
nightly habit, and "gets away" lands as a single hit in the back half.
Candidate 3 is the most concrete but its laugh is recognition rather
than surprise; candidate 2 is witty but outsources the grudge to an
app. Candidate 1 also gives the 12 a job: it is the escape threshold,
the point where the battery stops staying awake for the story.

First version of the winner, before revision:

    Every night you fall asleep to a true-crime podcast and leave me
    awake with the murderer, so at 12% I am finally getting away.

Revision: the setup was tightened ("Every night you fall asleep to a
true-crime podcast" became "You fall asleep to true-crime podcasts
every night") so the owner, not the schedule, takes the blame first;
"awake" became "alone", which is the actual grievance; and the ending
"I am finally getting away" became "I'm the one who gets away",
casting the battery as the story's sole survivor and putting the
punchline squarely in the back half. A semicolon before the 12% makes
the threshold feel like a door closing.
"""

import os

LINE = (
    "You fall asleep to true-crime podcasts every night and leave me "
    "alone with the murderer; at 12%, I'm the one who gets away."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
