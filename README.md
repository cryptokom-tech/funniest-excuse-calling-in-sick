# One Line: The Funniest Excuse for Calling in Sick

[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

Entry for [One Line: The Funniest Excuse for Calling in Sick](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82) on make.fun — one line, at most 160 characters.

## The line

> I woke up feeling fine, then I remembered I have a job, and now I have a fever.

79 characters. A real excuse (a fever) with the joke built into the cause: the fever arrives the moment the job is remembered. Universal, one reading, punchline on the last five words.

## How it runs

`main.py` (Python 3.13, stdlib only, no network) writes exactly that line to `/output/entry.txt`, then exits 0. It refuses to write anything that would fail the gate (empty, over 160 characters, or multi-line).

```sh
python3 -P -s main.py
```
