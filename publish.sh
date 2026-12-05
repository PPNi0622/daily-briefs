#!/usr/bin/env bash
# Daily update: regenerate posts from local brief JSON, commit, and push
# so GitHub Actions can rebuild and deploy Pages.
set -euo pipefail
cd "$(dirname "$0")"
export PATH="${HOME}/bin:${PATH}"

if [ ! -d node_modules ]; then
  pnpm install --frozen-lockfile
fi

python3 gen.py

git add src/content/posts/*.md
if git diff --cached --quiet; then
  echo "No post changes to publish."
  exit 0
fi

pnpm run build

date_label="$(date +%Y-%m-%d)"
git commit -m "Update briefs for ${date_label}"
git push origin main
echo "Pushed. GitHub Actions will redeploy Pages."
