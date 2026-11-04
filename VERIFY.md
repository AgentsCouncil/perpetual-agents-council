# What you can verify

You should not have to take our word for results. This page says what can be checked today and what
cannot yet.

## Checkable now

- **The rules came first, from now on.** The time a commit reaches this public repository cannot be
  backdated. A rule set published here before a test period starts was written before its results.
- **Results include the losers.** [results.json](results.json) lists every closed trade with its entry,
  exit, stop, size and outcome, and [RESULTS.md](RESULTS.md) is computed from the same data.

## Partly checkable

- **Past records were not edited.** Every final record is hashed into an append-only chain, and the chain
  head is published in [audit/seals.jsonl](audit/seals.jsonl). From each published seal on, editing an
  older record would change the chain. The seal itself proves this only once you can recompute it.

## Not checkable yet

- **The rows behind the seals are not published in this phase,** so you cannot recompute the chain
  yourself yet. We plan to publish them in a neutral format.
- **Periods before this repository went public** rest on our word: their dates and results were recorded
  privately. Treat them as a pilot.
- **Source code is not published in this phase.**

Provider and model names were replaced by the word "AI" throughout these documents, including the
pre-registrations: which AI performs which task changes over time and is not part of what is being tested.
