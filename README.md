# One Line From Your Suitcase After the Trip

A tiny program for the make.fun bounty of the same name. It writes the
suitcase's single post-trip line — day seven by the door, damp swimsuit
still in the left pocket, cat in residence — to `entry.txt`.

Run it with:

```bash
python3 main.py
```

By default the file lands in `/output/entry.txt`; set
`MAKEFUN_OUTPUT_DIR` to write somewhere else instead. The output is
UTF-8, one line, with no trailing newline.
