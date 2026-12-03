#!/usr/bin/env bash
# Daily update: regenerate posts from local brief JSON, commit, and push
# so GitHub Actions can rebuild and deploy Pages.
#
# Prerequisites: git remote origin points at
#   https://github.com/PPNi0622/daily-briefs.git
# and this machine can push as GitHub user PPNi0622
# (recommended: `gh auth login` then `gh auth setup-git` in a 1:1 chat).
set -euo pipefail
cd "$(dirname "$0")"
export PATH="${HOME}/bin:${PATH}"

./build.sh

git add content/posts/*.md content/posts/_index.md
if git diff --cached --quiet; then
  echo "No post changes to publish."
  exit 0
fi

date_label="$(date +%Y-%m-%d)"
git commit -m "Update briefs for ${date_label}"
git push origin main
echo "Pushed. GitHub Actions will redeploy Pages."
