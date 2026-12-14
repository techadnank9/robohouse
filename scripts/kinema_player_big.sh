#!/usr/bin/env bash
# Wrapper so Kinema's Unity render player opens a large window (RENDERLINK_PLAYER=scripts/kinema_player_big.sh).
exec "${KINEMA_PLAYER:-$HOME/Documents/hbench-unity/Builds/Render/KinemaRender.app/Contents/MacOS/KinemaRender}" \
  -screen-fullscreen 0 -screen-width "${HB_W:-1280}" -screen-height "${HB_H:-760}" "$@"
