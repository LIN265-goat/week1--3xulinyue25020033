#!/usr/bin/env bash
# 任务1 配套：一键造出 Linux 命令练习用的演示目录 ~/week2_lab
# 用法：chmod +x setup_lab.sh && ./setup_lab.sh
set -euo pipefail

LAB="$HOME/week2_lab"

# 只清理本脚本自己造出来的 demo 目录，不碰 ~/week2_lab/task2
if [ -d "$LAB/demo" ]; then
    rm -rf "$LAB/demo"
fi

mkdir -p "$LAB/demo/sub"
cd "$LAB/demo"

touch a.txt b.txt
echo "hello ros" > a.txt
echo "ros is a robot operating system" >> a.txt
echo "ros in sub dir" > sub/inner.txt
echo "python is easy" > note.md

echo "=== 目录已生成：$LAB ==="
if command -v tree >/dev/null 2>&1; then
    tree "$LAB"
else
    echo "（未安装 tree，用 find 代替；可 sudo apt install -y tree）"
    find "$LAB" | sort
fi

echo
echo "接下来可以试："
echo "  cd $LAB && grep -rn \"ros\" ."
