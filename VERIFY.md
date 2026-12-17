# Verify

Run the entry the way the grader does:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 -P -s main.py
cat /tmp/entry.txt
```

Expected: one sentence, 1–180 characters, naming the fourth 2 AM
opening, with the punchline in the final words. Running it twice
produces byte-identical output (no randomness, no network, no input).

`main.py` also self-checks before writing: it refuses an empty or
over-length entry and anything that is not exactly one sentence.
