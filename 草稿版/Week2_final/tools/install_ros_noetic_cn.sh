#!/usr/bin/env bash
# 在 Ubuntu 20.04 (focal) 上安装 ROS Noetic —— 针对国内网络环境
#
# 解决三个典型卡点：
#   1. packages.ros.org 太慢        → 换清华 TUNA 镜像
#   2. apt-key 从 GitHub 拉取失败   → 改从 keyserver.ubuntu.com 拉
#   3. rosdep init 连不上 GitHub    → 改从 gitee 镜像拉 + 清华 rosdistro 索引
#
# 用法：
#   chmod +x install_ros_noetic_cn.sh
#   ./install_ros_noetic_cn.sh
#
# 已安装过会自动跳过安装阶段，只做环境变量与校验。
# 注意：整个过程要下载约 1~2 GB，请保持有线网络连接（你机器的 AX211 无线不可用）。

set -uo pipefail

ROS_DISTRO_NAME="noetic"
KEY_ID="C1CF6E31E6BADE8868B172B4F42ED6FBAB17C654"

GREEN='\033[0;32m'; YELLOW='\033[0;33m'; RED='\033[0;31m'; NC='\033[0m'
ok()   { printf "${GREEN}[ OK ]${NC} %s\n" "$*"; }
warn() { printf "${YELLOW}[WARN]${NC} %s\n" "$*"; }
bad()  { printf "${RED}[FAIL]${NC} %s\n" "$*"; }
step() { printf "\n\033[1m>>> %s\033[0m\n" "$*"; }

# ---------- 0. 前置检查 ----------
step "0/7 前置检查"
if [ "$(lsb_release -sc 2>/dev/null)" != "focal" ]; then
    bad "当前不是 Ubuntu 20.04 (focal)，Noetic 只支持 focal。检测到：$(lsb_release -sc 2>/dev/null)"
    exit 1
fi
ok "系统为 Ubuntu 20.04 (focal)"

if [ "$(id -u)" -eq 0 ]; then
    warn "检测到以 root 运行，脚本内的 sudo 会被跳过"
fi

# ---------- 1. 已安装则跳过 ----------
step "1/7 检查是否已安装"
if dpkg -s "ros-${ROS_DISTRO_NAME}-desktop-full" >/dev/null 2>&1; then
    ok "ros-${ROS_DISTRO_NAME}-desktop-full 已安装，跳过安装阶段"
    SKIP_INSTALL=1
else
    SKIP_INSTALL=0
    ok "尚未安装，开始安装"
fi

if [ "$SKIP_INSTALL" -eq 0 ]; then
    # ---------- 2. 换清华源 ----------
    step "2/7 配置清华 ROS 镜像源"
    echo "deb https://mirrors.tuna.tsinghua.edu.cn/ros/ubuntu/ focal main" \
        | sudo tee /etc/apt/sources.list.d/ros1-latest.list >/dev/null
    ok "已写入 /etc/apt/sources.list.d/ros1-latest.list"

    # ---------- 3. 导入 GPG 公钥（避开 GitHub） ----------
    step "3/7 导入 ROS GPG 公钥"
    if apt-key list 2>/dev/null | grep -q "F42ED6FBAB17C654"; then
        ok "公钥已存在"
    else
        curl -sSL "http://keyserver.ubuntu.com/pks/lookup?op=get&search=0x${KEY_ID}" \
            | sudo apt-key add - >/dev/null 2>&1 \
            && ok "公钥导入成功（keyserver.ubuntu.com）" \
            || sudo apt-key adv --keyserver hkp://keyserver.ubuntu.com:80 --recv-key "${KEY_ID}" \
            && ok "公钥导入成功（apt-key adv）"
    fi

    # ---------- 4. 安装 ----------
    step "4/7 apt update + 安装 ros-noetic-desktop-full（约 1~2 GB，耐心等）"
    sudo apt update || { bad "apt update 失败，检查网络与源"; exit 1; }

    sudo apt install -y "ros-${ROS_DISTRO_NAME}-desktop-full" \
        "ros-${ROS_DISTRO_NAME}-turtlesim" \
        "ros-${ROS_DISTRO_NAME}-rqt-graph" \
        "ros-${ROS_DISTRO_NAME}-rqt-plot" \
        || { bad "ROS 安装失败"; exit 1; }
    ok "ROS 主包安装完成"
fi

# ---------- 5. 环境变量 ----------
step "5/7 写入环境变量到 ~/.bashrc"
BASHRC="$HOME/.bashrc"
LINE_ROS="source /opt/ros/${ROS_DISTRO_NAME}/setup.bash"
if grep -qF "$LINE_ROS" "$BASHRC" 2>/dev/null; then
    ok "~/.bashrc 已包含 $LINE_ROS"
else
    printf '\n# ROS %s\n%s\n' "$ROS_DISTRO_NAME" "$LINE_ROS" >> "$BASHRC"
    ok "已追加到 ~/.bashrc"
fi

LINE_WS="source ~/catkin_ws/devel/setup.bash"
if grep -qF "$LINE_WS" "$BASHRC" 2>/dev/null; then
    ok "~/.bashrc 已包含工作空间 overlay"
else
    printf '# catkin 工作空间（overlay，目录不存在时忽略）\n[ -f ~/catkin_ws/devel/setup.bash ] && %s\n' "$LINE_WS" >> "$BASHRC"
    ok "已追加工作空间 overlay 配置"
fi

# shellcheck disable=SC1090
source "$BASHRC" 2>/dev/null || source "/opt/ros/${ROS_DISTRO_NAME}/setup.bash"

# ---------- 6. rosdep ----------
step "6/7 初始化 rosdep（失败自动走国内镜像）"
sudo apt install -y python3-rosdep python3-rosinstall python3-rosinstall-generator \
    python3-wstool build-essential >/dev/null 2>&1
ok "rosdep 相关依赖已安装"

if [ -f /etc/ros/rosdep/sources.list.d/20-default.list ]; then
    ok "rosdep 已经 init 过，跳过"
else
    if sudo rosdep init >/dev/null 2>&1; then
        ok "rosdep init 成功（直连可用）"
    else
        warn "sudo rosdep init 直连失败，改用 gitee 镜像"
        sudo mkdir -p /etc/ros/rosdep/sources.list.d
        curl -fsSL "https://gitee.com/ohhuo/rosdistro/raw/master/rosdep/sources.list.d/20-default.list" \
            | sudo tee /etc/ros/rosdep/sources.list.d/20-default.list >/dev/null \
            && ok "已从 gitee 获取 20-default.list" \
            || bad "gitee 也失败，请改用：pip3 install rosdepc && rosdepc init && rosdepc update"
    fi
fi

export ROSDISTRO_INDEX_URL="https://mirrors.tuna.tsinghua.edu.cn/rosdistro/index-v4.yaml"
if rosdep update >/dev/null 2>&1; then
    ok "rosdep update 成功（清华索引）"
else
    warn "rosdep update 失败，可稍后重试或用 rosdepc"
fi

# ---------- 7. 验证 ----------
step "7/7 安装结果验证"
if [ -f "/opt/ros/${ROS_DISTRO_NAME}/setup.bash" ]; then
    ok "/opt/ros/${ROS_DISTRO_NAME}/setup.bash 存在"
else
    bad "安装似乎没成功，请回看上面的报错"
    exit 1
fi

echo "--- 版本信息 ---"
rosversion -d 2>/dev/null && rosversion roslaunch 2>/dev/null
echo "--- ROS 环境变量 ---"
printenv | grep -E '^ROS' | sort

echo
ok "完成。请【关闭所有终端后重新打开】，再执行 roscore 验证。"
echo "提示：新终端里要先 source（重开终端才会自动执行 .bashrc）："
echo "    source /opt/ros/${ROS_DISTRO_NAME}/setup.bash"
