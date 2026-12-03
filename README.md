# One Sentence, One Unpopular Truth

An entry for the make.fun bounty of the same name: say one unpopular
truth, in exactly one sentence.

## The sentence

> That 'quick question' in the chat is never quick — it is a meeting that was too lazy to send a calendar invite.

111 characters, one line, no more and no less. It is the whole entry.

## What this program does

`main.py` (Python 3.13, standard library only) holds the sentence as a
constant, then:

1. checks it is real text — not blank, a single line, between 1 and
   200 characters, valid UTF-8, ending in a full stop, with no double
   spaces hiding inside it;
2. writes it verbatim to `entry.txt` inside the directory given by the
   `MAKEFUN_OUTPUT_DIR` environment variable, and nowhere else.

If the sentence ever failed a check, or the output folder could not be
written, the program prints the reason and exits `0` cleanly instead
of crashing — a bad entry should fail quietly, not blow up the run.

## How to run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Run it twice and the two `entry.txt` files are byte-identical: the
output is fully deterministic.
