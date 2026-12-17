#!/usr/bin/env bash
# day-02/git_flow.sh  - run:  bash day-02/git_flow.sh
# The team Git flow in a throwaway repo: main, a feature branch, a commit, a merge.
set -euo pipefail
T=$(mktemp -d); cd "$T"
git init -q -b main . && git config user.email "intern@example.com" && git config user.name "Intern"
echo "# Notes app" > README.md && git add README.md && git commit -qm "first commit"
git switch -qc feature/health
echo "GET /health returns ok" >> README.md && git commit -qam "add health endpoint notes"
echo "Branches: $(git branch --format='%(refname:short)' | tr '\n' ' ')"
git switch -q main && git merge -q --no-ff feature/health -m "merge feature/health"
echo "Commits on main: $(git rev-list --count main)"
echo "Last message: $(git log -1 --pretty=%s)"
git branch -qd feature/health && echo "Feature branch deleted after merge"
rm -rf "$T"
