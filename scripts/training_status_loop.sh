#!/usr/bin/env bash
# Every 10 min: refresh docs/training/STATUS.md from the GPU VM and push only those files.
cd "$(dirname "$0")/.."
while true; do
  .venv/bin/python scripts/training_status.py "${1:-can_learn_gpu_s*}" && \
  git add docs/training/STATUS.md docs/training/training_curves.png && \
  git commit -qm "Training status: $(grep -o '\*\*[0-9.]*%\*\*' docs/training/STATUS.md | head -2 | tr '\n' ' ')$(date +%H:%M)" && \
  { git pull -q --rebase --autostash; git push -q; }
  sleep "${HB_EVERY:-600}"
done
