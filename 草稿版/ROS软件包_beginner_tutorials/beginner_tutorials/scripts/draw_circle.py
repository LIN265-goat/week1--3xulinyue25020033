#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""任务5.3：用 Python 控制 turtlesim 小乌龟画圆。

原理：同时给线速度 linear.x 和角速度 angular.z 一个非零常量，
      乌龟就会"一边前进一边转弯"，轨迹是一个圆，半径 r = linear.x / angular.z。
      本例 v = 1.0 m/s、w = 1.0 rad/s → r = 1 m，一圈约 2π ≈ 6.28 s。

运行（先确认 5.2 的 rostopic pub 已经 Ctrl+C 停掉）：
    rosrun beginner_tutorials draw_circle.py
    rosrun beginner_tutorials draw_circle.py _linear_speed:=1.0 _angular_speed:=0.5   # 半径变 2 m
    rosrun beginner_tutorials draw_circle.py _rate:=20                                 # 提高发布频率
"""

import sys

import rospy
from geometry_msgs.msg import Twist


def build_twist(linear_x, angular_z):
    """按需构造一条 Twist 速度指令（未设置的字段默认就是 0）。"""
    vel = Twist()
    vel.linear.x = linear_x
    vel.linear.y = 0.0
    vel.linear.z = 0.0
    vel.angular.x = 0.0
    vel.angular.y = 0.0
    vel.angular.z = angular_z
    return vel


def main():
    rospy.init_node('draw_circle', anonymous=False)

    # 用私有参数(~xx)读取，好处是不改代码就能调半径：
    #   rosrun ... _linear_speed:=1.0 _angular_speed:=0.5
    linear_speed = rospy.get_param('~linear_speed', 1.0)
    angular_speed = rospy.get_param('~angular_speed', 1.0)
    topic = rospy.get_param('~cmd_vel_topic', '/turtle1/cmd_vel')
    rate_hz = rospy.get_param('~rate', 10.0)

    if abs(angular_speed) < 1e-6:
        rospy.logfatal("angular_speed 不能为 0，否则只能走直线，画不出圆")
        sys.exit(1)

    radius = abs(linear_speed / angular_speed)

    # queue_size=10 与 talker 同理：发不出去时最多缓冲 10 条
    pub = rospy.Publisher(topic, Twist, queue_size=10)
    rate = rospy.Rate(rate_hz)
    cmd = build_twist(linear_speed, angular_speed)

    rospy.loginfo("开始画圆: topic=%s, v=%.2f m/s, w=%.2f rad/s → 半径 ≈ %.2f m",
                  topic, linear_speed, angular_speed, radius)

    try:
        while not rospy.is_shutdown():
            pub.publish(cmd)   # 周期性重复发同一速度，乌龟持续运动
            rate.sleep()
    finally:
        # 退出前补发一次全 0 速度，让乌龟停在原地，而不是保持最后一个速度
        try:
            pub.publish(build_twist(0.0, 0.0))
        except rospy.ROSException:
            pass  # 已经 shutdown 的话发不出去，忽略
        rospy.loginfo("draw_circle 结束，已发送停止指令")


if __name__ == '__main__':
    try:
        main()
    except rospy.ROSInterruptException:
        pass
