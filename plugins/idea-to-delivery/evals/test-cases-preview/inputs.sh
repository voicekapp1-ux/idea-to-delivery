#!/usr/bin/env bash
# Copies this case's inputs from the plugin's samples/ into the empty workspace. Runs only with --scaffold.
set -e
s="$(dirname "${BASH_SOURCE[0]}")/../../samples"
cp "$s/team-profile.md" "$s/finished/story-ACM-412.md" .
