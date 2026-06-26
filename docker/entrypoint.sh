#!/bin/bash
set -e

echo `whoami`

source /opt/ros/humble/setup.bash

sudo service ssh start

# =========================
# Foxglove Bridge
# =========================
echo "[INFO] Starting Foxglove Bridge..."

ros2 launch foxglove_bridge foxglove_bridge_launch.xml \
    port:=8765 \
    address:=0.0.0.0