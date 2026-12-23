#!/bin/bash
# Update main from this branch the only safe way (CLAUDE.md, Branching): merge main in, one commit-tree commit on top of main, refuse a
# conflicted merge or any deletion. Usage: MSG="..." bash lab/port/ship-main.sh   (deletions meant on purpose: ALLOW_DEL=1)
B=$(git rev-parse --abbrev-ref HEAD); [ -n "$MSG" ] || { echo "MSG?"; exit 1; }
git fetch -q origin && git merge --no-edit -q origin/main; [ -z "$(git diff --name-only --diff-filter=U)" ] || { echo CONFLICT; exit 1; }
[ -z "$(git status --porcelain -uno | grep -v '^ M')" ] || { echo "index not clean"; exit 1; }
c=$(git commit-tree HEAD^{tree} -p origin/main -m "$MSG") || exit 1
D=$(git diff --diff-filter=D --name-only origin/main $c); [ -z "$D" ] || [ -n "$ALLOW_DEL" ] || { echo "DELETES $D"; exit 1; }
git push -q origin $c:refs/heads/main && git fetch -q origin && git merge -q --no-edit origin/main && git push -q origin $B && echo "main at $(git rev-parse --short origin/main)"
