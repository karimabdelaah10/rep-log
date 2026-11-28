#!/bin/bash
# usage: MSG="..." _tools/release.sh   — bumps the service-worker cache version, commits and pushes
set -e
cd "$(dirname "$0")/.."
v=$(grep -oE "rep-log-v[0-9]+" sw.js | grep -oE "[0-9]+$"); n=$((v+1))
sed -i "s/rep-log-v$v/rep-log-v$n/" sw.js
git add -A index.html sw.js img _tools
git commit -q -m "$MSG (v$n)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Xo1M5eXf6wTGtadD7AMnZX"
git push -q origin HEAD
echo "released v$n $(git rev-parse --short HEAD)"
