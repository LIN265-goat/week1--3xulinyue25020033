#!/usr/bin/env bash
# Week2 任务1（Linux 命令）+ 任务2（Python 基础）一键执行脚本。
# 用法：在终端里执行  bash ~/Desktop/Week2_交付包_2026-12-07/一键跑任务1和2.sh
# 说明：所有命令和输出都打印在当前终端，直接截图即可。

set -u

echo "################ 任务1：Linux 基础命令 ################"

# 1.1 文件管理：创建 / 复制 / 移动 / 删除
echo
echo "---- 1.1 文件管理（touch/cp/mv/rm/ls -l）----"
mkdir -p "$HOME/week2_lab/demo/sub"
cd "$HOME/week2_lab/demo" || exit 1
touch a.txt b.txt
echo "hello ros" > a.txt
echo "ros is a robot operating system" >> a.txt
echo "ros in sub dir" > sub/inner.txt
echo "python is easy" > note.md
cp a.txt sub/c.txt
mv b.txt d.txt
echo "\$ ls -l"
ls -l
echo "（现象：sub/c.txt 出现，b.txt 被改名为 d.txt）"

# 1.2 grep -rn 搜索关键字
echo
echo "---- 1.2 grep -rn 在文件内容里搜 ros ----"
echo "\$ grep -rn \"ros\" ."
grep -rn "ros" .
echo "（-r 递归进子目录，所以能看到 ./sub/inner.txt 那一行；-n 显示行号）"

# 1.3 apt 安装软件并用 dpkg 验证
echo
echo "---- 1.3 apt 安装 tree 并验证 ----"
if command -v tree >/dev/null 2>&1; then
    echo "tree 已安装，跳过 apt install（如需重拍，先 sudo apt remove -y tree）"
else
    echo "\$ sudo apt install -y tree"
    sudo apt install -y tree
fi
echo "\$ dpkg -l | grep tree"
dpkg -l | grep tree

# 1.4 ps 与 kill 终止进程
echo
echo "---- 1.4 ps 查看并 kill 进程 ----"
sleep 300 & DEMO_PID=$!
echo "\$ sleep 300 &   # 演示进程 PID=$DEMO_PID"
echo "\$ ps -ef | grep sleep"
ps -ef | grep '[s]leep 300'
echo "\$ kill -9 $DEMO_PID"
kill -9 "$DEMO_PID" 2>/dev/null
sleep 1
echo "\$ ps -ef | grep sleep   # 再次确认"
ps -ef | grep '[s]leep 300' || echo "（进程已不存在，证明 kill 生效）"

echo
echo "################ 任务2：Python 基础编程 ################"

TASK2="$HOME/Desktop/Week2_交付包_2026-12-07/Week2_final/code/task2_python"
mkdir -p "$HOME/Desktop/Week2_task2"
cp "$TASK2/hello.py" "$TASK2/sum.py" "$HOME/Desktop/Week2_task2/"
cd "$HOME/Desktop/Week2_task2" || exit 1

echo
echo "---- 2.1 hello.py ----"
echo "\$ cat hello.py"
cat hello.py
echo "\$ python3 hello.py"
python3 hello.py

echo
echo "---- 2.2 sum.py 第一组：输入 2 和 3 ----"
echo "\$ python3 sum.py"
printf '2\n3\n' | python3 sum.py

echo
echo "---- 2.2 sum.py 第二组：输入 -2 和 5 ----"
echo "\$ python3 sum.py"
printf -- '-2\n5\n' | python3 sum.py

echo
echo "################ 全部执行完毕 ################"
echo "截图要点：每张图要让命令和输出出现在同一屏。"
echo "对应截图清单：01_linux_file_ops.png ~ 07_python_sum_case2.png"
