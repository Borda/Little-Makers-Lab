#!/bin/sh
# Typeset labs in an Ubuntu container, as the hosted build does. Usage: tools/ubuntu/check.sh [lab ...]
# The container works on a copy of the source files and only reads the finished renders.
set -eu
cd "$(dirname "$0")/../.."
mkdir -p build/models
docker build --quiet --tag little-makers-ubuntu tools/ubuntu >/dev/null
git ls-files --cached --others --exclude-standard | while IFS= read -r file; do
	if [ -f "$file" ]; then printf '%s\n' "$file"; fi
done | COPYFILE_DISABLE=1 tar -cf - -T - |
	docker run --rm --interactive \
		--volume "$PWD/build/models:/models:ro" --volume little-makers-uv:/root/.cache/uv \
		little-makers-ubuntu sh -c '
			mkdir -p /work/build && cd /work
			tar --warning=no-unknown-keyword -xf -
			ln -s /models build/models
			/opt/uv/bin/uv sync --quiet --locked --no-default-groups
			exec .venv/bin/python tools/typeset_all.py "$@"' sh "$@"
