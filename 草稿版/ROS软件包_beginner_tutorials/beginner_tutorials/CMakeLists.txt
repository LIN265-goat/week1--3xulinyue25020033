cmake_minimum_required(VERSION 3.0.2)
project(beginner_tutorials)

# 本包只有 Python 节点，所以只需要 rospy / std_msgs / geometry_msgs 三个依赖
find_package(catkin REQUIRED COMPONENTS
  rospy
  std_msgs
  geometry_msgs
)

catkin_package()

# ---------------------------------------------------------------------------
# 关键：把 scripts/ 下的 Python 节点注册成"可执行程序"
#
# 作用：catkin_make 时会把这些脚本拷到 devel/lib/beginner_tutorials/ 下并
#       加上执行权限，这样 rosrun / roslaunch 才能按包名找到它们。
# 注意：脚本自身仍需要 chmod +x，并且首行 shebang 必须是 python3（Noetic 没有 python2）。
# ---------------------------------------------------------------------------
catkin_install_python(PROGRAMS
  scripts/hello_ros.py
  scripts/talker.py
  scripts/listener.py
  scripts/listener_no_anon.py
  scripts/draw_circle.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
