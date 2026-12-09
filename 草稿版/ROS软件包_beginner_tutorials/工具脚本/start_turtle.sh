#!/usr/bin/env bash
# 一键启动 ROS1 Noetic 的 turtlesim 小乌龟。
# 用法：
#   chmod +x tools/start_turtle.sh
#   ./tools/start_turtle.sh              # 只启动仿真窗口
#   ./tools/start_turtle.sh --teleop     # 同时启动键盘控制（终端需保持焦点）
# 退出：Ctrl+C。脚本只会清理【自己启动的】roscore / turtlesim，不会杀掉你原本开着的 roscore。

set -uo pipefail

# 1. 加载 ROS 环境
if [ -f /opt/ros/noetic/setup.bash ]; then
    # shellcheck disable=SC1091
    source /opt/ros/noetic/setup.bash
else
    echo "[FAIL] 找不到 /opt/ros/noetic/setup.bash；请先运行 tools/install_ros_noetic_cn.sh" >&2
    exit 1
fi

# 2. 确认 turtlesim 已安装
if ! rospack find turtlesim >/dev/null 2>&1; then
    echo "[FAIL] 未找到 turtlesim；请执行：sudo apt install -y ros-noetic-turtlesim" >&2
    exit 1
fi

STARTED_ROSCORE=0
ROSCORE_PID=""
TURTLE_PID=""

cleanup() {
    trap - INT TERM EXIT
    if [ -n "$TURTLE_PID" ]; then
        kill "$TURTLE_PID" 2>/dev/null || true
    fi
    if [ "$STARTED_ROSCORE" -eq 1 ] && [ -n "$ROSCORE_PID" ]; then
        kill "$ROSCORE_PID" 2>/dev/null || true
    fi
    echo "[INFO] 已清理本脚本启动的进程（你原有的 roscore 不受影响）"
}
trap cleanup INT TERM EXIT

# 3. roscore：已在跑就复用，没跑才启动
if rosnode list >/dev/null 2>&1; then
    echo "[ OK ] 复用已运行的 roscore"
else
    echo "[INFO] roscore 未运行，正在启动（日志：/tmp/week2_roscore.log）…"
    roscore >/tmp/week2_roscore.log 2>&1 &
    ROSCORE_PID=$!
    STARTED_ROSCORE=1
    for _ in $(seq 1 30); do
        if rosnode list >/dev/null 2>&1; then
            break
        fi
        sleep 0.5
    done
    if ! rosnode list >/dev/null 2>&1; then
        echo "[FAIL] roscore 启动超时，请查看 /tmp/week2_roscore.log" >&2
        exit 1
    fi
    echo "[ OK ] roscore 已就绪"
fi

# 4. 启动仿真窗口
echo "[INFO] 启动 turtlesim_node，仿真窗口即将弹出…"
rosrun turtlesim turtlesim_node &
TURTLE_PID=$!

# 5. 可选键盘控制：必须放前台，否则读不到终端按键
if [ "${1:-}" = "--teleop" ]; then
    echo "[INFO] 启动 turtle_teleop_key；请把鼠标点到此终端后按方向键控制"
    rosrun turtlesim turtle_teleop_key
else
    echo "[INFO] 未启用键盘控制；需要时另开终端运行：rosrun turtlesim turtle_teleop_key"
    wait "$TURTLE_PID"
fi
