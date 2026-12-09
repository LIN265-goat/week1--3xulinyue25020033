#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""任务4.4：订阅者 listener —— 订阅 /chatter，收到就打印。

运行：
    rosrun beginner_tutorials listener.py
预期：终端持续打印
    [INFO] [....]: I heard: [hello world 【待核对ROS时间戳】]
"""

import rospy
from std_msgs.msg import String


def callback(msg):
    # 每收到一条消息，rospy 就在内部线程里调用一次这个回调。
    # msg 是 std_msgs/String，内容在 msg.data 里。
    rospy.loginfo("I heard: [%s]", msg.data)


def listener():
    # anonymous=True 让节点名变成 /listener_12345_6789 这种唯一名字，
    # 所以可以同时开多个 listener 而不会互相顶掉。
    rospy.init_node('listener', anonymous=True)

    # Subscriber(话题名, 消息类型, 回调函数)
    # 话题名写相对名 'chatter'，会解析成 /chatter（全局同名的那个）
    rospy.Subscriber('chatter', String, callback)

    # spin() 让程序停在这里不退出，一直等消息；内部是阻塞循环。
    # 没有 spin()（或等价的 sleep 循环），脚本注册完订阅就退出，一条也收不到。
    rospy.spin()


if __name__ == '__main__':
    listener()
