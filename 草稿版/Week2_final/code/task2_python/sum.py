#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""任务2-2：分两次读入整数，计算并输出两数之和。

运行：python3 sum.py
第一组：输入 2、3   → 输出 5
第二组：输入 -2、5  → 输出 3
"""


def main():
    # input() 拿到的是字符串，必须用 int() 转成整数才能相加，
    # 否则 "2" + "3" 会得到 "23"。
    first = int(input("请输入第一个整数："))
    second = int(input("请输入第二个整数："))

    total = first + second
    print("两数之和为：", total)


if __name__ == "__main__":
    main()
