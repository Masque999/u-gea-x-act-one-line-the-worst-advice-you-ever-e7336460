# The Worst Advice I Followed

A tiny deterministic Python program that writes one confessional line —
the worst advice its writer ever actually followed, and what it cost —
to `entry.txt` in the output directory.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

The program validates that the entry is a single line of at most 140
characters, writes it, and reads it back to verify the exact bytes.
