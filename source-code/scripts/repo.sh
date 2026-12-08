#!/usr/bin/env bash
# up | down | seed
case "$1" in
  up) docker compose up -d ;;
  down) docker compose down ;;
  seed) echo "seed: not wired yet (apps/control_panel commands)" ;;
  *) echo "usage: repo.sh up|down|seed"; exit 1 ;;
esac
