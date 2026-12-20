#!/usr/bin/env bash
# Print HTTP(S) destinations added since a Git revision, using Lychee's own parser.
set -euo pipefail
export LC_ALL=C
base=$1
shift
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT

dump_links() {
    lychee --config lychee.toml --dump --scheme http --scheme https --hidden "$@" | sort
}

dump_links "$@" > "$scratch/current"
# An amended push can leave the previous tip outside every branch fetched by checkout.
if [[ ${GITHUB_EVENT_NAME:-} == push && $base =~ ^[0-9a-f]{40}$ && ! $base =~ ^0+$ ]] &&
    ! git cat-file -e "$base^{tree}" 2>/dev/null; then
    if ! GIT_TERMINAL_PROMPT=0 git fetch --no-tags --depth=1 origin "$base"; then
        echo "Could not fetch previous push tip $base." >&2
    fi
fi

if git cat-file -e "$base^{tree}" 2>/dev/null; then
    mkdir "$scratch/base"
    git archive "$base" | tar -x -C "$scratch/base"
    (cd "$scratch/base" && dump_links "$@") > "$scratch/previous"
else
    echo "No comparison revision available. Checking every web link." >&2
    : > "$scratch/previous"
fi

# Compare counts before deduplicating so a new citation to an existing URL is checked too.
comm -13 "$scratch/previous" "$scratch/current" | uniq
