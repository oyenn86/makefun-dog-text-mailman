# The Funniest Text Your Dog Would Send You

[![make.fun bounty](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![entry rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/oyenn86/makefun-dog-text-mailman/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![entry reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/oyenn86/makefun-dog-text-mailman/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

An entry for the [make.fun](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
bounty "The Funniest Text Your Dog Would Send You" ($2 in USDC).

## The entry

> hi. defeated the mailman (he returns tomorrow, brave), buried one slipper for emergencies, and have been starving since breakfast (20 mins ago). walkies?

153 characters, one line. The joke stacks a dog's whole day into one
status report: a heroic victory over the mailman (with grudging
respect for his daily return), a guilty confession reframed as
emergency planning - one slipper, implying the other's fate goes
unreported - a starvation clock that started twenty minutes ago,
and a one-word negotiation to close, the way every dog text would.

## How it runs

`python3 main.py` writes the line to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt`). The program keeps the rejected
candidates in the source with notes on why each lost, and asserts the
single-line and 160-character rules before writing.

## Verification

Run twice; output is deterministic and identical both times.
Length and single-line shape are asserted in code on every run.

## License

MIT - see [LICENSE](LICENSE).
