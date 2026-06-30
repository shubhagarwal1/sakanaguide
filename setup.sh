#!/usr/bin/env bash
# Sakana Fugu CLI — one-command setup.
# Creates a virtualenv, installs deps, asks for your API key, and installs the `fugu` command.
set -e

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

echo "🐡  Setting up Sakana Fugu CLI in $DIR"

# 1. Virtualenv + deps
python3 -m venv .venv
.venv/bin/pip install -q --upgrade pip
.venv/bin/pip install -q -r requirements.txt

# 2. .env (don't overwrite an existing one)
if [ ! -f .env ]; then
  echo ""
  read -r -p "Paste your Sakana Fugu API key (fish_...): " KEY
  cat > .env <<EOF
FUGU_API_KEY=$KEY
FUGU_BASE_URL=https://api.sakana.ai/v1
EOF
  echo "✓ Saved key to .env (git-ignored)"
else
  echo "✓ .env already exists — leaving it as is"
fi

# 3. Install `fugu` alias into the user's shell rc
RC="$HOME/.zshrc"
[ -n "$ZSH_VERSION" ] || RC="$HOME/.zshrc"
ALIAS="alias fugu='$DIR/.venv/bin/python $DIR/chat.py'"
if ! grep -qF "$DIR/chat.py" "$RC" 2>/dev/null; then
  {
    echo ""
    echo "# Sakana Fugu CLI"
    echo "$ALIAS"
  } >> "$RC"
  echo "✓ Added 'fugu' command to $RC"
else
  echo "✓ 'fugu' command already in $RC"
fi

echo ""
echo "Done! Run:  source $RC   then type:  fugu"
echo "Or right now:  .venv/bin/python chat.py"
