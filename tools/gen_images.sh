#!/bin/bash
# Usage: GOOGLE_AI_API_KEY=... tools/gen_images.sh  — generates missing images from images.tsv
D=$(cd "$(dirname "$0")/.." && pwd); OUT="$D/public/assets/img"; GEN=~/.claude/skills/banana/scripts/generate.py
STYLE=" Soft diffused studio light, gentle natural contact shadow, commercial packshot for a Korean skincare e-commerce catalog, Aesop minimal style."
while IFS=$'\t' read -r name ratio prompt; do
  [ -f "$D/tools/raw/raw_$name.png" ] && continue
  [[ $name == p-* ]] && full="$prompt.$STYLE" || full="$prompt."
  for try in 1 2 3; do
    res=$(python3 "$GEN" --resolution 1K --aspect-ratio "$ratio" --prompt "$full" 2>&1)
    path=$(echo "$res" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("path",""))' 2>/dev/null)
    if [ -n "$path" ] && [ -f "$path" ]; then mkdir -p "$D/tools/raw"; mv "$path" "$D/tools/raw/raw_$name.png"; echo "ok $name"; break; fi
    echo "fail $name ($try): $(echo "$res" | tail -2)"; sleep 20
  done
done < "$D/tools/images.tsv"
echo DONE
