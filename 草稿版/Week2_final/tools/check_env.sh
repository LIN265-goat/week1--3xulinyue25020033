#!/usr/bin/env bash
# Week2 环境自检 —— 任务 0 / 任务 3 的截图素材
# 用法：chmod +x check_env.sh && ./check_env.sh
# 说明：任何一项失败都不会中断脚本，最后会给出修复建议。
set -uo pipefail

GREEN='\033[0;32m'; YELLOW='\033[0;33m'; RED='\033[0;31m'; BOLD='\033[1m'; NC='\033[0m'
ok()      { printf "${GREEN}[ OK ]${NC} %s\n" "$*"; }
warn()    { printf "${YELLOW}[WARN]${NC} %s\n" "$*"; }
bad()     { printf "${RED}[FAIL]${NC} %s\n" "$*"; }
section() { printf "\n${BOLD}===== %s =====${NC}\n" "$*"; }

FIX=()

section "1. 系统信息"
lsb_release -a 2>/dev/null || cat /etc/os-release
echo "内核      : $(uname -r)"
echo "架构      : $(uname -m)"
echo "用户      : $(whoami)"
echo "主机名    : $(hostname)"
echo "时区      : $(timedatectl 2>/dev/null | grep -i 'Time zone' || echo 未知)"

section "2. Python 3"
if command -v python3 >/dev/null 2>&1; then
    ok "$(python3 --version 2>&1)"
else
    bad "python3 未安装"
    FIX+=("安装 Python3：sudo apt install -y python3")
fi

section "3. ROS Noetic"
if [ -f /opt/ros/noetic/setup.bash ]; then
    ok "/opt/ros/noetic/setup.bash 存在"
    # shellcheck disable=SC1091
    source /opt/ros/noetic/setup.bash
else
    bad "未找到 /opt/ros/noetic/setup.bash —— ROS Noetic 没装"
    FIX+=("安装 ROS：cd ~/Week2/tools && ./install_ros_noetic_cn.sh")
fi

if [ -n "${ROS_DISTRO:-}" ]; then
    ok "ROS_DISTRO=${ROS_DISTRO}"
else
    warn "ROS_DISTRO 为空（当前 shell 还没 source ROS 环境）"
fi

echo "--- 与 ROS 相关的环境变量 ---"
printenv | grep -E '^ROS|^PYTHONPATH|^CMAKE_PREFIX_PATH' | sort || warn "没有任何 ROS 环境变量"
echo "（至少应有 ROS_DISTRO、ROS_MASTER_URI、ROS_PACKAGE_PATH、ROS_ROOT）"

section "4. ROS 常用命令"
for c in roscore rosrun roslaunch rostopic rosnode rospack; do
    if command -v "$c" >/dev/null 2>&1; then
        ok "$c -> $(command -v "$c")"
    else
        bad "$c 找不到"
        FIX+=("补齐 ROS 命令：确认已 source /opt/ros/noetic/setup.bash")
    fi
done

section "5. 关键功能包"
for p in turtlesim rqt_graph rqt_plot; do
    if rospack find "$p" >/dev/null 2>&1; then
        ok "$p 已安装"
    else
        warn "$p 未安装"
        FIX+=("sudo apt install -y ros-noetic-$p")
    fi
done

section "6. 工作空间"
if [ -d "$HOME/catkin_ws/devel" ]; then
    ok "$HOME/catkin_ws 已编译（devel 存在）"
    if [ -d "$HOME/catkin_ws/src/beginner_tutorials" ]; then
        ok "功能包 beginner_tutorials 存在"
        SCRIPT_DIR="$HOME/catkin_ws/src/beginner_tutorials/scripts"
        if [ -d "$SCRIPT_DIR" ]; then
            N_EXEC=$(find "$SCRIPT_DIR" -maxdepth 1 -name '*.py' -perm -u+x | wc -l)
            N_ALL=$(find "$SCRIPT_DIR" -maxdepth 1 -name '*.py' | wc -l)
            if [ "$N_ALL" -gt 0 ] && [ "$N_EXEC" -eq "$N_ALL" ]; then
                ok "scripts 下 $N_ALL 个 .py 都有执行权限"
            else
                warn "scripts 下 $N_EXEC/$N_ALL 个 .py 可执行"
                FIX+=("chmod +x ~/catkin_ws/src/beginner_tutorials/scripts/*.py")
            fi
        fi
    else
        warn "还没有 beginner_tutorials 功能包（任务 4.2 会建）"
    fi
else
    warn "$HOME/catkin_ws 尚未编译（任务 4.1 会建）"
fi

section "7. 工具链"
for c in git tree curl; do
    if command -v "$c" >/dev/null 2>&1; then
        ok "$c: $($c --version 2>&1 | head -n 1)"
    else
        warn "$c 未安装"
        FIX+=("sudo apt install -y $c")
    fi
done
if command -v code >/dev/null 2>&1; then
    ok "VS Code: $(code --version 2>/dev/null | head -n 1)"
else
    warn "code 不在 PATH（你的 VS Code 装法可能不在 ~/.local/bin 里）"
fi

section "8. rosdep"
if command -v rosdep >/dev/null 2>&1; then
    ok "rosdep 可用"
    if [ -f /etc/ros/rosdep/sources.list.d/20-default.list ]; then
        ok "rosdep 已 init"
    else
        warn "rosdep 未 init（国内建议用 rosdepc 或装 ROS 脚本里的 gitee 镜像）"
    fi
else
    warn "rosdep 未安装"
    FIX+=("sudo apt install -y python3-rosdep")
fi

section "汇总"
if [ ${#FIX[@]} -eq 0 ]; then
    ok "环境齐全，可以开始任务 1–5"
else
    warn "还有 ${#FIX[@]} 项需要处理："
    i=1
    for f in "${FIX[@]}"; do
        echo "  $i) $f"
        i=$((i + 1))
    done
fi
