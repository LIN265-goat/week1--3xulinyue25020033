#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""任务4.4 对照实验：listener 去掉 anonymous=True 的版本。

用途：解释任务书那句"删掉 listener 里的 anonymous=True 后再开第二个 listener，
      观察第一个会怎样"。

实验步骤：
    终端1: rosrun beginner_tutorials listener_no_anon.py   # 节点名固定为 /listener
    终端2: rosrun beginner_tutorials listener_no_anon.py   # 又注册一个 /listener
现象：ROS Master 认为这是"同一个节点的新实例"，把先启动的那个注销掉，
      终端1 打印 shutdown 相关信息后退出，最终只剩终端2 在收消息。

对比：listener.py 带 anonymous=True，节点名自动加后缀，两个都能同时活着。
"""

import rospy
from std_msgs.msg import String


def callback(msg):
    rospy.loginfo("[no_anon] I heard: [%s]", msg.data)


def listener():
    # 注意：这里没有 anonymous=True，节点名就是固定的 /listener
    rospy.init_node('listener')
    rospy.loginfo("[no_anon] 本节点名 = %s", rospy.get_name())
    rospy.Subscriber('chatter', String, callback)
    rospy.spin()


if __name__ == '__main__':
    listener()
