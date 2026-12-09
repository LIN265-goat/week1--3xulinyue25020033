#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""任务4.4：发布者 talker —— 以 10 Hz 向 /chatter 话题发字符串。

运行：
    rosrun beginner_tutorials talker.py
预期：终端持续打印
    [INFO] [....]: hello world 【待核对ROS时间戳】
"""

import rospy
from std_msgs.msg import String


def talker():
    # queue_size=10：发布缓冲队列长度。订阅者处理不及时、网络短暂拥塞时，
    # 最多缓存 10 条待发消息，超出的旧消息会被丢掉（丢旧不丢新）。
    pub = rospy.Publisher('chatter', String, queue_size=10)

    # anonymous=True：给节点名自动加"_时间戳_随机数"后缀，避免同名节点互相顶掉。
    rospy.init_node('talker', anonymous=True)

    # 10 Hz：每秒循环 10 次
    rate = rospy.Rate(10)

    # is_shutdown() 在收到 Ctrl+C（SIGINT）或节点被 Master 注销时变为 True，
    # 循环随之结束，节点优雅退出，而不是被强杀。
    while not rospy.is_shutdown():
        hello_str = "hello world %s" % rospy.get_time()
        rospy.loginfo(hello_str)
        pub.publish(hello_str)
        rate.sleep()  # 按 rate 补足剩余时间，保证稳定 10 Hz


if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        # Ctrl+C 时 rospy 可能抛这个异常，属正常退出，不用报错
        pass
