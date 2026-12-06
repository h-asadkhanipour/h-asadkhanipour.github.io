#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
gh repo list h-asadkhanipour --visibility public --source --limit 200 \
  --json name,description,url,homepageUrl,primaryLanguage,pushedAt \
  --jq 'map(select(.name != "h-asadkhanipour.github.io")) | sort_by(.pushedAt) | reverse' \
  > repos.json
echo "Wrote repos.json"
