#!/bin/sh
# Run from the repository root with make install.
set -eu

run() {
    if [ "${DRY_RUN:-0}" = 1 ]; then
        printf '%s\n' "$*"
    else
        "$@"
    fi
}

fail() {
    echo "$*" >&2
    exit 1
}

platform=$(uname -s)
case "$platform" in
    MINGW*|MSYS*|CYGWIN*) echo "Skipping installation on Windows."; exit 0 ;;
    Darwin|Linux) ;;
    *) fail "Installation requires macOS or apt-based Linux." ;;
esac

# Never recreate an existing environment or install into a system interpreter.
python=.venv/bin/python
if [ -e .venv ] || [ -L .venv ]; then
    [ -f .venv/pyvenv.cfg ] && [ -x "$python" ] ||
        fail "Existing .venv is incomplete. Move it aside before retrying."
    "$python" -c 'import sys; sys.exit(sys.prefix == sys.base_prefix or sys.version_info < (3, 10))' ||
        fail "Existing .venv must use Python 3.10 or later. Move it aside before retrying."
fi

if [ "$platform" = Darwin ]; then
    command -v brew >/dev/null || fail "Install Homebrew first (https://brew.sh)."
    if ! command -v uv >/dev/null; then
        run brew install uv
    fi
    if ! command -v pre-commit >/dev/null; then
        run brew install pre-commit
    fi
    if ! command -v python3.11 >/dev/null; then
        run brew install python@3.11
    fi
    if ! command -v xelatex >/dev/null && [ ! -x /Library/TeX/texbin/xelatex ]; then
        run brew install --cask basictex
    fi
    if ! command -v inkscape >/dev/null && [ ! -x /Applications/Inkscape.app/Contents/MacOS/inkscape ]; then
        run brew install --cask inkscape
    fi
    if ! command -v blender >/dev/null && [ ! -x /Applications/Blender.app/Contents/MacOS/Blender ]; then
        run brew install --cask blender
    fi
    if [ ! -f "$HOME/Library/Fonts/NotoSans-Regular.ttf" ] || [ ! -f "$HOME/Library/Fonts/NotoSans-Bold.ttf" ]; then
        run brew install --cask font-noto-sans
    fi
    if [ ! -x "$python" ]; then
        run uv venv --python 3.13 .venv
    fi
else
    command -v apt-get >/dev/null || fail "Linux installation requires apt-get."
    set -- apt-get
    if [ "$(id -u)" != 0 ]; then
        command -v sudo >/dev/null || fail "Installing system packages requires sudo."
        set -- sudo apt-get
    fi
    run "$@" update
    run "$@" install -y python3 python3-venv texlive-xetex lmodern fonts-noto-core inkscape blender pre-commit
    if [ ! -x "$python" ]; then
        run python3 -c 'import sys; sys.version_info >= (3, 10) or sys.exit("Python 3.10+ required")'
        run python3 -m venv .venv
    fi
fi

if [ "$platform" = Darwin ] || command -v uv >/dev/null; then
    run uv pip install --python "$python" --extra test -r pyproject.toml
else
    if [ -x "$python" ] && ! "$python" -m pip --version >/dev/null 2>&1; then
        run "$python" -m ensurepip
    fi
    run "$python" -m pip install '.[test]'
fi
