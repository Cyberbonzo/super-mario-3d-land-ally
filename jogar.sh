#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "$(readlink -f -- "$0")")"
mkdir -p logs
exec ./SuperMario3DLandRecompiled >logs/game.log 2>&1
