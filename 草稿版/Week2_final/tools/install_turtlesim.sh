#!/usr/bin/env bash
# 单独安装 ROS1 Noetic 的 turtlesim 小乌龟，以及本周验证用的 rqt 工具。
# 用法：chmod +x tools/install_turtlesim.sh && ./tools/install_turtlesim.sh
# 已装会自动跳过安装，只做验证。

set -uo pipefail

ok()   { printf '[ OK ] %s\n' "$*"; }
warn() { printf '[WARN] %s\n' "$*"; }
bad()  { printf '[FAIL] %s\n' "$*" >&2; }

# 1. 确认 ROS 环境
if [ ! -f /opt/ros/noetic/setup.bash ]; then
    bad "找不到 /opt/ros/noetic/setup.bash，请先安装 ROS Noetic：tools/install_ros_noetic_cn.sh"
    exit 1
fi
# shellcheck disable=SC1091
source /opt/ros/noetic/setup.bash

DISTRO="$(rosversion -d 2>/dev/null || printf '%s' "${ROS_DISTRO:-}")"
if [ "$DISTRO" != "noetic" ]; then
    bad "检测到 ROS 发行版是 '$DISTRO'，本包面向 noetic。请确认环境后再装。"
    exit 1
fi
ok "ROS 发行版：noetic"

# 2. 已装就跳过
if dpkg -s "ros-${DISTRO}-turtlesim" >/dev/null 2>&1; then
    ok "ros-${DISTRO}-turtlesim 已安装，跳过安装阶段"
else
    echo ">>> 安装 ros-${DISTRO}-turtlesim 与 rqt 验证工具…"
    sudo apt update
    sudo apt install -y \
        "ros-${DISTRO}-turtlesim" \
        "ros-${DISTRO}-rqt-graph" \
        "ros-${DISTRO}-rqt-plot" \
        || { bad "apt 安装失败，请检查网络与 ROS 源"; exit 1; }
    ok "安装完成"
fi

# 3. 验证
if rospack find turtlesim >/dev/null 2>&1; then
    ok "rospack 找到 turtlesim：$(rospack find turtlesim)"
else
    bad "rospack 仍找不到 turtlesim，请重开终端或 source /opt/ros/noetic/setup.bash"
    exit 1
fi

for p in rqt_graph rqt_plot; do
    if rospack find "$p" >/dev/null 2>&1; then
        ok "$p 可用"
    else
        warn "$p 未找到（附加题才需要）：sudo apt install -y ros-${DISTRO}-${p//_/-}"
    fi
done

echo
echo "下一步："
echo "  ./tools/start_turtle.sh              # 只开小乌龟窗口"
echo "  ./tools/start_turtle.sh --teleop     # 同时开键盘控制"
echo "  rostopic list | grep turtle          # 看 /turtle1/cmd_vel 与 /turtle1/pose"
