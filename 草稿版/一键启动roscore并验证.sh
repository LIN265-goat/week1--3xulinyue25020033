#!/usr/bin/env bash
# ============================================================
# 一键在后台启动 roscore 并自动验证（解决"拒绝连接 / Errno 111"）
# 用法：bash 一键启动roscore并验证.sh
# 效果：跑一次即可，roscore 在后台常驻；之后任意终端直接 rosrun
# 停止：pkill -f roscore   （或保留它，实验全程都开着）
# ============================================================
set -uo pipefail

LOG="$HOME/roscore_auto.log"

# 1. 加载 ROS 环境
if [ -f /opt/ros/noetic/setup.bash ]; then
    # shellcheck disable=SC1091
    source /opt/ros/noetic/setup.bash
else
    echo "[FAIL] 找不到 /opt/ros/noetic/setup.bash，ROS 可能没装好" >&2
    exit 1
fi

# 2. 已经在跑就复用，不重复启动
if rostopic list >/dev/null 2>&1; then
    echo "[ OK ] roscore 已经在运行，无需重复启动"
    echo "--- 当前话题 ---"
    rostopic list
    exit 0
fi

# 3. 后台启动（日志写到 ~/roscore_auto.log）
echo "[INFO] roscore 未运行，正在后台启动…"
echo "[INFO] 日志文件：$LOG"
nohup roscore > "$LOG" 2>&1 &
PID=$!
echo "[INFO] roscore 进程 PID=[$PID]（动态值，报告里标【待核对】）"

# 4. 轮询等待就绪，最多 20 秒
READY=0
for i in $(seq 1 40); do
    if rostopic list >/dev/null 2>&1; then
        READY=1
        break
    fi
    sleep 0.5
done

if [ "$READY" -eq 1 ]; then
    echo "[ OK ] roscore 已就绪！现在可以在任意终端跑节点了。"
    echo "--- 当前话题 ---"
    rostopic list
    echo "--- 当前节点 ---"
    rosnode list
    echo
    echo "下一步验证："
    echo "  source ~/catkin_ws/devel/setup.bash"
    echo "  rosrun beginner_tutorials hello_ros.py"
    echo "  rosrun turtlesim turtlesim_node"
else
    echo "[FAIL] roscore 启动超时（20 秒），日志尾部如下：" >&2
    tail -n 30 "$LOG" >&2
    echo >&2
    echo "请把上面的日志内容发给助教排查。" >&2
    exit 1
fi
