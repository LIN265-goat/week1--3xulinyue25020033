#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""任务4.3：HelloWorld 节点（在 ROS 里打印一句话）。

运行前：
    cd ~/catkin_ws && catkin_make && source devel/setup.bash
运行：
    rosrun beginner_tutorials hello_ros.py
"""

import os
import platform

import rospy


def main():
    # init_node 必须最先调用：它负责向 ROS Master 注册本节点、解析名字空间。
    # 注册成功后这个进程才真正"成为"一个 ROS 节点。
    rospy.init_node('hello_ros_node', anonymous=False)

    rospy.loginfo("===== Hello ROS! =====")
    rospy.loginfo("节点名       : %s", rospy.get_name())
    rospy.loginfo("Python 版本  : %s", platform.python_version())
    rospy.loginfo("Master 地址  : %s", os.environ.get('ROS_MASTER_URI', '(未设置)'))
    rospy.loginfo("当前时刻     : %.3f", rospy.get_time())

    # loginfo 会同时输出到：当前终端、~/.ros/log/ 下的日志文件、以及 /rosout 话题
    print("HelloWorld 节点执行完毕（进程正常退出）")


if __name__ == '__main__':
    main()
