#!/usr/bin/env bash
# Set up 3 parallel folders (git worktrees), one per feature, each on its own branch.
# Run once, from inside your local clone of shadcn-admin, AFTER chore/demo-prep is merged into main.
set -euo pipefail

git checkout main
git pull --ff-only

git worktree add -b feat/help-center     ../sa-help-center     main
git worktree add -b feat/download-report ../sa-download-report main
git worktree add -b feat/empty-states    ../sa-empty-states    main

for d in ../sa-help-center ../sa-download-report ../sa-empty-states; do
  (cd "$d" && pnpm install --frozen-lockfile --ignore-scripts)
done

git worktree list
# Then open 3 terminals (in the run, the PM bot does this after G1):
#   cd ../sa-help-center     && claude     -> paste prompts/01-help-center.md
#   cd ../sa-download-report && claude     -> paste prompts/02-download-report.md
#   cd ../sa-empty-states    && claude     -> paste prompts/03-empty-states.md
#
# Dev servers in parallel need different ports:
#   pnpm dev --port 5173 / 5174 / 5175
#
# Reset after a take (between take 1 and take 2):
#   git worktree remove --force ../sa-help-center      && git branch -D feat/help-center
#   git worktree remove --force ../sa-download-report  && git branch -D feat/download-report
#   git worktree remove --force ../sa-empty-states     && git branch -D feat/empty-states
#   (remote branches/PRs from take 1: see RUN-SHEET.md, "two takes")
