#!/usr/bin/env bash
# ============================================================
# Week2 逐任务可复制命令（每段可单独复制到终端运行）
# 说明：# ===== 任务X ===== 之间是独立的一段，一次复制一段即可。
#      所有引号/括号都是英文半角，直接粘贴不会因全角字符报错。
# ============================================================

# ===== 先修复 roscore 拒绝连接：开两个终端 =====
# 终端1（常驻，不要关，按 Ctrl+C 才退出）：
#   roscore
# 终端2（验证 master 已起来）：
#   source /opt/ros/noetic/setup.bash
#   rostopic list
# 能看到 /rosout 就说明连接恢复，再做下面任何任务。

# ===== 任务1：Linux 文件操作 =====
mkdir -p ~/week2_lab/demo/sub
cd ~/week2_lab/demo
touch a.txt b.txt
echo "hello ros" > a.txt
echo "ros is a robot operating system" >> a.txt
echo "ros in sub dir" > sub/inner.txt
echo "python is easy" > note.md
cp a.txt sub/c.txt
mv b.txt d.txt
ls -R ~/week2_lab/demo
grep -rn "ros" .

# ===== 任务1：安装 tree 并看目录 =====
sudo apt update
sudo apt install -y tree
tree ~/week2_lab/demo
dpkg -l tree | grep tree

# ===== 任务1：进程与 kill（PID 每次不同，按实际填）=====
sleep 300 &
ps -ef | grep sleep
kill -9 PID
ps -ef | grep sleep

# ===== 任务2：生成并运行 hello.py =====
mkdir -p ~/week2_lab/task2
cat > ~/week2_lab/task2/hello.py <<'PY'
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
def main():
    print("Hello, Python!")

if __name__ == "__main__":
    main()
PY
chmod +x ~/week2_lab/task2/hello.py
python3 ~/week2_lab/task2/hello.py

# ===== 任务2：生成并运行 sum.py（运行时依次输入 2 回车 3 回车）=====
cat > ~/week2_lab/task2/sum.py <<'PY'
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
def main():
    first = int(input("请输入第一个整数："))
    second = int(input("请输入第二个整数："))
    print("两数之和为：", first + second)

if __name__ == "__main__":
    main()
PY
chmod +x ~/week2_lab/task2/sum.py
python3 ~/week2_lab/task2/sum.py

# ===== 任务3：ROS 环境验证（roscore 已在终端1 跑）=====
source /opt/ros/noetic/setup.bash
rosnode list
printenv | grep ROS

# ===== 任务4：编译与节点（工作空间已建好，验证即可）=====
source /opt/ros/noetic/setup.bash
source ~/catkin_ws/devel/setup.bash
cd ~/catkin_ws && catkin_make
rospack find beginner_tutorials
rosrun beginner_tutorials hello_ros.py

# ===== 任务4：talker + listener（各开一个终端，先 source）=====
# 终端A：rosrun beginner_tutorials talker.py
# 终端B：rosrun beginner_tutorials listener.py
# 终端C：rostopic echo /chatter | head -n 5
# 看关系图：rqt_graph

# ===== 任务5.1：键盘控制小乌龟（两个终端，先 source）=====
# 终端A：rosrun turtlesim turtlesim_node
# 终端B：rosrun turtlesim turtle_teleop_key

# ===== 任务5.2：话题控制走直线（单条，含完整花括号）=====
rostopic list
rostopic info /turtle1/cmd_vel
rostopic pub -r 2 /turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'

# ===== 任务5.3：生成并运行 draw_circle.py（独立版，不依赖 catkin）=====
cat > ~/week2_lab/draw_circle.py <<'PY'
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import rospy
from geometry_msgs.msg import Twist

def build_twist(v, w):
    vel = Twist()
    vel.linear.x = v
    vel.angular.z = w
    return vel

def main():
    rospy.init_node('draw_circle', anonymous=False)
    v = rospy.get_param('~linear_speed', 1.0)
    w = rospy.get_param('~angular_speed', 1.0)
    if abs(w) < 1e-6:
        rospy.logfatal("angular_speed cannot be 0")
        sys.exit(1)
    radius = abs(v / w)
    pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
    rate = rospy.Rate(10.0)
    rospy.loginfo("start circle: v=%.2f w=%.2f radius=%.2f", v, w, radius)
    cmd = build_twist(v, w)
    try:
        while not rospy.is_shutdown():
            pub.publish(cmd)
            rate.sleep()
    finally:
        try:
            pub.publish(build_twist(0.0, 0.0))
        except rospy.ROSException:
            pass
        rospy.loginfo("draw_circle stopped")

if __name__ == '__main__':
    try:
        main()
    except rospy.ROSInterruptException:
        pass
PY
chmod +x ~/week2_lab/draw_circle.py
source /opt/ros/noetic/setup.bash
python3 ~/week2_lab/draw_circle.py

# ===== 附加题：双乌龟（先确保 roscore 在跑）=====
# source ~/catkin_ws/devel/setup.bash
# roslaunch beginner_tutorials multi_turtle.launch
