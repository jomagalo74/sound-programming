#!/usr/bin/env bash
# Run every test suite, render the demos and check the rendered media.
# Usage: scripts/check_all.sh            (from the repository root)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/build"
rm -rf "$OUT" && mkdir -p "$OUT/demos"

echo "== Unit tests"
for dir in "$ROOT"/projects/*/2026 "$ROOT"/tools/*; do
  echo "-- ${dir#$ROOT/}"
  (cd "$dir" && python -m unittest -q)
done

echo "== Demo renders"
for dir in "$ROOT"/projects/*/2026; do
  [ -f "$dir/demo.py" ] || continue
  name="$(basename "$(dirname "$dir")")"
  mkdir -p "$OUT/demos/$name"
  # demos write into the working directory: run each one in its own output folder
  (cd "$OUT/demos/$name" && PYTHONPATH="$dir" python "$dir/demo.py" > /dev/null)
done

echo "== Media QA on rendered demos"
python "$ROOT/tools/media-qa/media_qa.py" "$OUT"/demos/*/*.wav --expect-rate 48000 --max-dropout 0.5

echo "== Patch archive inventory is up to date"
python "$ROOT/tools/patch-inspector/patch_inspector.py" "$ROOT/archive" --root "$ROOT/archive" --strict > "$OUT/inventory-table.md"
tail -n +"$(grep -n '^| Patch |' "$ROOT/archive/INVENTORY.md" | cut -d: -f1)" "$ROOT/archive/INVENTORY.md" | diff -u - "$OUT/inventory-table.md"
echo "All checks passed."
