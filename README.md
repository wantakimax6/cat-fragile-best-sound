# Fragile Makes the Best Sound

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/wantakimax6/cat-fragile-best-sound/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/wantakimax6/cat-fragile-best-sound/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Fcat--fragile--best--sound-blue)](https://github.com/wantakimax6/cat-fragile-best-sound)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**Fragile Makes the Best Sound** is an entry for the
[make.fun bounty **The Funniest One-Line Excuse Your Cat Gave for
Knocking It Over**](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
— one funny line, at most 280 characters: the excuse a cat gives
for knocking something over, in the cat's own voice.

The line:

> You said, 'Careful, that's fragile,' which in cat translates to 'this one makes the best sound.'

The comedy is a translation failure. The human thinks "careful,
that's fragile" is a warning that protects the object; the cat
hears a product review — fragile things are exactly the ones worth
knocking over, because they make the best sound on the way down.
The warning did not fail to stop the cat, it is why the cat chose
that object, and the cat is not sorry in the slightest. Checked
against every published entry in the bounty at build time (148
submissions enumerated by full paging, all 148 titles and the 18
readable entry texts checked): no exact match, and the key beats
("fragile", "best sound", "translates", "careful") appear in none
of them — the field was crowded with sunbeam evictions, gravity
audits and rent jokes, so this line deliberately goes elsewhere.

## How it works

`main.py` assembles the line from its three beats (the human's
warning, the cat's translation, the "best sound" payoff),
validates it against the bounty gate (UTF-8, 1–280 characters,
single line, no leading/trailing space, beats in comic order),
and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or
`/output/entry.txt` when the variable is not set. The line is 96
characters. The program is deterministic: every run writes the
identical bytes, and it reads the file back to verify them.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
