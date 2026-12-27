#!/bin/bash
# after a merge of main: lines of main that are gone from the shared files
for f in OEE-NOTES.md .gitignore CLAUDE.md lab/port/ask-read.js index.html; do echo "$f lost: $(comm -23 <(git show origin/main:$f | sort -u) <(sort -u $f) | wc -l)"; grep -c "^<<<<<<<\|^>>>>>>>" $f; done; comm -23 <(git show origin/main:CLAUDE.md | sort -u) <(sort -u CLAUDE.md) | cut -c1-200
