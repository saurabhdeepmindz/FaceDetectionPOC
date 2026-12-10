#!/usr/bin/env bash
# Stops the admin application. Data is kept. Usage: ./stop.sh   (./stop.sh --wipe also deletes the database and cache volumes)
. "$(dirname "$0")/common.sh"; need_env
if [ "${1:-}" = "--wipe" ]; then
  read -r -p "This deletes ALL data of this installation. Type YES to continue: " a; [ "$a" = "YES" ] || { echo "Cancelled."; exit 1; }
  "${COMPOSE[@]}" down -v
else
  "${COMPOSE[@]}" down
fi
echo "Stopped."
