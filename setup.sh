#!/usr/bin/env bash
# Set up this repo on a new machine: venv, dependencies, and VS Code.
set -euo pipefail
cd "$(dirname "$0")"

want=$(cat .python-version)
py=""
for c in "python$want" python3; do
  if command -v "$c" >/dev/null; then py=$c; break; fi
done
if [ -z "$py" ]; then
  echo "Python $want not found. Install it from https://www.python.org/downloads/ and run this again."
  exit 1
fi
have=$("$py" -c 'import sys; print(f"{sys.version_info[0]}.{sys.version_info[1]}")')
if [ "$have" != "$want" ]; then
  echo "Note: using Python $have. .python-version asks for $want."
fi

if [ ! -x .venv/bin/python ]; then
  "$py" -m venv .venv
  echo "Created .venv with Python $have"
fi
.venv/bin/python -m pip install -q --upgrade pip
.venv/bin/python -m pip install -q -r requirements.txt
.venv/bin/python -m pip install -q -e .
echo "Installed requirements and the aoc package into .venv"

# Put the VS Code 'code' command on PATH (macOS), if it is not there yet.
vscode_bin="/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code"
if ! command -v code >/dev/null && [ -x "$vscode_bin" ]; then
  mkdir -p "$HOME/.local/bin"
  ln -sf "$vscode_bin" "$HOME/.local/bin/code"
  echo "Linked 'code' into ~/.local/bin"
  case ":$PATH:" in
    *":$HOME/.local/bin:"*) ;;
    *) echo "Add ~/.local/bin to your PATH, e.g.: echo 'export PATH=\"\$HOME/.local/bin:\$PATH\"' >> ~/.zprofile" ;;
  esac
fi

if command -v code >/dev/null || [ -x "$HOME/.local/bin/code" ]; then
  code_cmd=$(command -v code || echo "$HOME/.local/bin/code")
  "$code_cmd" --install-extension ms-python.python >/dev/null
  "$code_cmd" --install-extension ms-python.debugpy >/dev/null
  echo "VS Code Python extensions installed"
  python3 tools/vscode-aoc/install.py >/dev/null 2>&1
  echo "AoC Helper extension installed (opens puzzles in the Integrated Browser)"
else
  echo "VS Code not found. Install it from https://code.visualstudio.com/ and run this again."
fi

echo
echo "Done. Open the repo with: code ."
