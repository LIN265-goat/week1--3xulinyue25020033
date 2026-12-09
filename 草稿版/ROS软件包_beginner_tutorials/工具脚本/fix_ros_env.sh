#!/usr/bin/env bash
# 修复 "rosrun: command not found" / "roscore: command not found"
# 根因：当前终端没有 source ROS 环境。本脚本自动查找 ROS、临时加载，
#      并可选把 source 写进 ~/.bashrc，让以后每个新终端自动可用。
#
# 用法：chmod +x fix_ros_env.sh && ./fix_ros_env.sh

set -uo pipefail

echo "=== 1. 查找 ROS 安装 ==="
ROS_SETUP=""
if [ -f /opt/ros/noetic/setup.bash ]; then
    ROS_SETUP=/opt/ros/noetic/setup.bash
else
    for d in /opt/ros/*; do
        if [ -f "$d/setup.bash" ]; then
            ROS_SETUP="$d/setup.bash"
            break
        fi
    done
fi

if [ -z "$ROS_SETUP" ]; then
    echo "[FAIL] /opt/ros 下找不到 setup.bash，说明 ROS 还没装。"
    echo "       先安装 ROS Noetic："
    echo "       bash /path/to/Week2_final/tools/install_ros_noetic_cn.sh"
    exit 1
fi
echo "[ OK ] 找到 $ROS_SETUP"

echo "=== 2. 检查 rosrun ==="
if command -v rosrun >/dev/null 2>&1; then
    echo "[ OK ] 当前终端已有 rosrun: $(command -v rosrun)"
else
    echo "[INFO] 当前终端没有 rosrun，正在加载 ROS 环境…"
    # shellcheck disable=SC1090
    source "$ROS_SETUP"
fi

if command -v rosrun >/dev/null 2>&1; then
    echo "[ OK ] rosrun 可用: $(command -v rosrun)"
else
    echo "[FAIL] source 之后仍找不到 rosrun，ROS 安装可能不完整，请重装。"
    exit 1
fi

echo "=== 3. 是否写入 ~/.bashrc，以后新终端自动可用？ ==="
printf '输入 y 确认（脚本会先备份 ~/.bashrc 为 ~/.bashrc.bak.week2）[y/N] '
read -r ans
case "$ans" in
    y|Y|yes|YES)
        cp ~/.bashrc ~/.bashrc.bak.week2
        if ! grep -qF "$ROS_SETUP" ~/.bashrc; then
            printf '\n# Week2 ROS 环境（由 fix_ros_env.sh 添加）\nsource %s\n' "$ROS_SETUP" >> ~/.bashrc
            echo "[ OK ] 已写入 ~/.bashrc，备份在 ~/.bashrc.bak.week2"
        else
            echo "[ OK ] ~/.bashrc 已有该配置，未重复写入"
        fi
        echo "[INFO] 运行 source ~/.bashrc 让当前终端立刻生效（或重开终端）"
        ;;
    *)
        echo "[INFO] 未修改 ~/.bashrc；每个新终端请手动执行：source $ROS_SETUP"
        ;;
esac

echo "=== 4. 检查工作空间（决定能否找到 beginner_tutorials 包）==="
if [ -f "$HOME/catkin_ws/devel/setup.bash" ]; then
    # shellcheck disable=SC1090
    source "$HOME/catkin_ws/devel/setup.bash"
    echo "[ OK ] 已加载 ~/catkin_ws/devel/setup.bash"
    if rospack find beginner_tutorials >/dev/null 2>&1; then
        echo "[ OK ] 能找到 beginner_tutorials: $(rospack find beginner_tutorials)"
    else
        echo "[WARN] 还找不到 beginner_tutorials 包。"
        echo "       请确认包在 ~/catkin_ws/src/beginner_tutorials，并执行过："
        echo "       cd ~/catkin_ws && catkin_make && source devel/setup.bash"
    fi
else
    echo "[WARN] 没有 ~/catkin_ws/devel/setup.bash，请先执行 catkin_make。"
fi

echo "=== 完成。现在可以试：rosrun beginner_tutorials hello_ros.py ==="
