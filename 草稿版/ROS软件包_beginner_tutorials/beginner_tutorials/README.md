# beginner_tutorials（Week2 练习包）

纯 Python 的 ROS Noetic 功能包，覆盖任务 4（话题通信）和任务 5（turtlesim）。

## 文件说明

| 文件 | 作用 |
|---|---|
| `scripts/hello_ros.py` | 任务 4.3 HelloWorld：注册节点并打印信息 |
| `scripts/talker.py` | 任务 4.4 发布者：10 Hz 向 `/chatter` 发 `std_msgs/String` |
| `scripts/listener.py` | 任务 4.4 订阅者：收 `/chatter`，打印 `I heard: [...]`，带 `anonymous=True` |
| `scripts/listener_no_anon.py` | 对照实验：去掉 `anonymous=True`，用来看同名节点互相顶掉 |
| `scripts/draw_circle.py` | 任务 5.3 画圆：周期性向 `/turtle1/cmd_vel` 发 `geometry_msgs/Twist` |
| `launch/talker_listener.launch` | 一条命令拉起 talker + listener（含 remap 示例注释） |
| `launch/multi_turtle.launch` | 附加题：`sim1` / `sim2` 两个 turtlesim 实例 |
| `CMakeLists.txt` | 末尾启用 `catkin_install_python`，把脚本注册进 devel 空间 |

## 快速开始

```bash
# 1. 放进工作空间并编译
cp -r <本包> ~/catkin_ws/src/beginner_tutorials
cd ~/catkin_ws
chmod +x src/beginner_tutorials/scripts/*.py
catkin_make
source devel/setup.bash

# 2. 话题通信（三个终端）
roscore
rosrun beginner_tutorials talker.py
rosrun beginner_tutorials listener.py

# 3. 看通信关系
rqt_graph

# 4. 画圆（先起 turtlesim）
rosrun turtlesim turtlesim_node
rosrun beginner_tutorials draw_circle.py

# 5. 附加题：双乌龟
roslaunch beginner_tutorials multi_turtle.launch
rostopic list | grep cmd_vel     # /sim1/turtle1/cmd_vel  /sim2/turtle1/cmd_vel
```

## 三个容易忘的点

1. **每个新终端都要 source**：`source /opt/ros/noetic/setup.bash` + `source ~/catkin_ws/devel/setup.bash`。
2. **脚本必须可执行**：`chmod +x scripts/*.py`，否则 `rosrun` 报 `Couldn't find executable`。
3. **shebang 必须是 `#!/usr/bin/env python3`**：Noetic 没有 python2，写 `python` 会出问题。
