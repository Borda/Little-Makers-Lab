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

profile=${INSTALL_PROFILE:-full}
case "$profile" in
    docs|lint|editor) needs_tex=no ;;
    full|test|vector|illustrated) needs_tex=yes ;;
    *) fail "Unknown INSTALL_PROFILE. Choose full, docs, lint, test, vector, illustrated or editor." ;;
esac

# Never recreate an existing environment or install into a system interpreter.
python=.venv/bin/python
if [ "$profile" != editor ] && { [ -e .venv ] || [ -L .venv ]; }; then
    [ -f .venv/pyvenv.cfg ] && [ -x "$python" ] ||
        fail "Existing .venv is incomplete. Move it aside before retrying."
    "$python" -c 'import sys; sys.exit(sys.prefix == sys.base_prefix or sys.version_info < (3, 11))' ||
        fail "Existing .venv must use Python 3.11 or later. Move it aside before retrying."
fi

if [ "$platform" = Darwin ]; then
    command -v brew >/dev/null || fail "Install Homebrew first (https://brew.sh)."
    if [ "$profile" = editor ]; then
        if ! command -v inkscape >/dev/null && [ ! -x /Applications/Inkscape.app/Contents/MacOS/inkscape ]; then
            run brew install --cask inkscape
        fi
        exit 0
    fi
    if ! command -v uv >/dev/null; then
        run brew install uv
    fi
    if { [ "$profile" = full ] || [ "$profile" = lint ]; } && ! command -v python3.11 >/dev/null; then
        run brew install python@3.11
    fi
    # The pre-commit link hook runs this system binary.
    if { [ "$profile" = full ] || [ "$profile" = lint ]; } && ! command -v lychee >/dev/null; then
        run brew install lychee
    fi
    if [ "$needs_tex" = yes ] && ! command -v xelatex >/dev/null && [ ! -x /Library/TeX/texbin/xelatex ]; then
        run brew install --cask basictex
    fi
    if { [ "$profile" = full ] || [ "$profile" = illustrated ]; } && ! command -v blender >/dev/null && [ ! -x /Applications/Blender.app/Contents/MacOS/Blender ]; then
        run brew install --cask blender
    fi
    if [ "$needs_tex" = yes ] && {
        [ ! -f "$HOME/Library/Fonts/NotoSans-Regular.ttf" ] || [ ! -f "$HOME/Library/Fonts/NotoSans-Bold.ttf" ]
    }; then
        run brew install --cask font-noto-sans
    fi
    default_python=3.13
else
    default_python=python3
    export PATH="$PATH:$HOME/.local/bin"
    if [ "$profile" = editor ] || [ "$needs_tex" = yes ] || ! command -v uv >/dev/null; then
        command -v apt-get >/dev/null || fail "Linux installation requires apt-get."
        set -- apt-get
        if [ "$(id -u)" != 0 ]; then
            command -v sudo >/dev/null || fail "Installing system packages requires sudo."
            set -- sudo apt-get
        fi
        # Hosted runners include unrelated feeds that can fail before Ubuntu packages are installed.
        ubuntu_sources=/etc/apt/sources.list.d/ubuntu.sources
        if [ "${RUNNER_ENVIRONMENT:-}" = github-hosted ] && [ -r "$ubuntu_sources" ]; then
            set -- "$@" -o "Dir::Etc::sourcelist=$ubuntu_sources" -o Dir::Etc::sourceparts=-
            run "$@" --no-list-cleanup update
        else
            run "$@" update
        fi
        if [ "$profile" = editor ]; then
            run "$@" install -y --no-install-recommends inkscape
            exit 0
        fi
        if ! command -v uv >/dev/null; then
            run "$@" install -y pipx
            run pipx install uv
        fi
        if [ "$needs_tex" = yes ]; then
            set -- "$@" install -y
            if [ "$profile" != full ]; then
                set -- "$@" --no-install-recommends
            fi
            set -- "$@" python3 texlive-xetex lmodern fonts-noto-core
            case "$profile" in
                # Ubuntu's Blender runs scripts on the system Python and does not require the NumPy they import.
                full|illustrated) set -- "$@" blender python3-numpy ;;
            esac
            run "$@"
        fi
    fi
fi

if [ ! -x "$python" ]; then
    python=${PYTHON_VERSION:-$default_python}
fi
# The website tests import MkDocs, so every profile that runs the tests installs it.
# Keep extra tools when switching profiles in an existing developer environment.
set -- uv sync --locked --inexact --python "$python"
case "$profile" in
    full) set -- "$@" --group test --group docs --group lint ;;
    docs) set -- "$@" --group docs ;;
    lint) set -- "$@" --only-group lint ;;
    test) set -- "$@" --group test --group docs ;;
esac
run "$@"
