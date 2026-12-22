# SPDX-License-Identifier: MIT
import os

# Golden Sixty-Five Decigram: 65g, 13.0g fragrance + 52g alcohol.
# Vanilla heaviest 2.2g, bergamot smallest 0.1g. Checkpoints 5.1/11.1/13.0.
RECIPE = (
    "Golden Sixty-Five Decigram, a J'adore-inspired perfume for "
    "one 65g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 52g perfumer's alcohol, "
    "base first: vanilla 2.2g, musk 1.4g, cedar 0.9g, blackberry "
    "0.6g; scale checkpoint 5.1g, reweigh if it misses. Heart "
    "next: jasmine 1.6g, rose 1.3g, lily-of-the-valley 0.8g, "
    "tuberose 0.6g, freesia 0.5g, plum 0.5g, orchid 0.4g, violet "
    "0.3g; checkpoint 11.1g. Top last: pear 0.6g, magnolia 0.4g, "
    "melon 0.3g, peach 0.3g, mandarin 0.2g, bergamot 0.1g, "
    "smallest because it shouts; checkpoint 13.0g fragrance. If "
    "any supplier IFRA limit is lower, cut that note to the limit "
    "and top up with alcohol. Cap, shake daily the first week, "
    "cure cool and dark 28 days; paper-test day 7 and 21, pear "
    "first, jasmine-rose heart, vanilla-musk trail. Patch test "
    "one spray on your inner forearm, wait 24 hours, wash off if "
    "it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
