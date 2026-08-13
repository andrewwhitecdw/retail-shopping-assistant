#!/bin/bash
# Test for the conditional cleanup logic in ci.yml
set -euo pipefail

TMPDIR=$(mktemp -d)
trap 'rm -rf "$TMPDIR"' EXIT

cd "$TMPDIR"

# Replicate the conditional cleanup block from the workflow
cleanup_compose() {
  if [ -d "retail-shopping-assistant" ]; then
    echo "Stopping Docker Compose services and removing images..."
    cd retail-shopping-assistant
    # docker compose commands are mocked here because docker is not available in the test env
    true
    cd ..
    echo "✅ Docker Compose services and images removed"
  else
    echo "⚠️ retail-shopping-assistant directory not found, skipping compose cleanup"
  fi
}

echo "=== Test: missing app directory ==="
cleanup_compose
echo ""

echo "=== Test: existing app directory ==="
mkdir -p retail-shopping-assistant
cleanup_compose
