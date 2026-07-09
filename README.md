# Wordle Solver using Information Theory

This is a Wordle solver written in Python that picks each guess by maximizing expected
information gain (Shannon entropy), rather than by heuristics or letter
frequency alone.
 
## How it works
 
1. **Feedback simulation** (`feedback.py`) — given a guess and a target word,
   computes the Green/Yellow/Black pattern Wordle would show, correctly
   handling duplicate letters
   
3. **Entropy-based guess selection** (`solver.py`) — for each candidate guess,
   the solver groups all remaining possible answers by the feedback pattern
   they'd produce. Treating group sizes as a probability distribution, it
   computes:
```
   H(guess) = -Σ p(pattern) * log2(p(pattern))
```
 
   The guess with the highest entropy is chosen — the one expected to split
   the remaining candidates into the most, smallest groups.
 
3. **Filtering** — after real feedback comes in (from typing in results from
   an actual Wordle game), the candidate pool is filtered down to only words
   consistent with that feedback, and the process repeats.
4. **Interactive mode** — run the solver alongside a real Wordle game: it
   suggests a guess, you play it and type back the G/Y/B result, it narrows
   down and suggests the next one.
 
## Usage
 
```bash
python3 main.py
```

The solver will suggest an opening guess, then prompt for feedback after each
round. Enter feedback as a 5-letter string using `G` (green), `Y` (yellow),
and `B` (black/gray) — e.g. `GYBBG`.
 
Run tests separately:
 
```bash
python3 test_feedback.py
```
 
## Notes

This project is yet to be optimized (as of July 9, 2026) and finding the entropy for the first guess means the
program needs to run over the full ~16,000 word list and is slow in pure Python. The known
good opening word, '"SLANE"' is hardcoded to skip this cost of time on every run. 
