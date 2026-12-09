# Week2 交付包 · Linux 基础 + Python + ROS1 Noetic + Turtlesim

> 一套**能跑能交**的 Week2 成品：源码、命令、报告框架、截图清单、自检脚本都已就位。
> 你只需：**读占位符清单 → 按执行清单跑一遍并截图 → 跑自检 → push**。
> **注意：本包不含任何 PNG 截图**，只提供 `imgs/截图清单.md`；请看开头的交付状态说明。

---

## 一、交付前必须完成的 5 件事

| # | 要做什么 | 改哪里 | 不改的后果 |
|---|---|---|---|
| 1 | 用实际组号替换 `【待核对组号】`，并重命名文件夹与报告文件 | `doc/徐麟越-组X-25020033-第2周.md` 文件名、封面表格、`README.md` | 文件名不符合提交规范，可能扣分 |
| 2 | 核对姓名 / 学号 / 完成日期 / 仓库地址 | 报告封面表格 | 身份信息错误 |
| 3 | 把 `student@example.com` 换成你 GitHub 账号邮箱 | `code/catkin_ws/src/beginner_tutorials/package.xml` | 维护者信息对不上；原中文占位符会导致编译失败 |
| 4 | 照 `截图拍摄执行清单.md` 拍 **26 张 PNG**，原样命名放入 `imgs/`（清单本体见 `imgs/截图清单.md`） | `imgs/` | 报告图片全是红叉 |
| 5 | 用 `tools/check_env.sh` 的实际输出替换文中所有 `【待核对…】` | 报告、`操作手册.md`、本文件 | 出现编造的实测数字 |

完整逐项说明见 **`交付前占位符清单.md`**。

---

## 二、目录结构

```
Week2_final/
├── README.md                          ← 本文件
├── 交付前占位符清单.md                 ← 交付前逐项替换
├── 任务拆解与执行清单.md               ← 任务→提交物、每任务源码/命令/预期输出/截图要点
├── 自检表.md                          ← 每项配一条可执行验证命令
├── 全量文件内容.md                    ← 逐文件全文（无省略）
├── 截图拍摄执行清单.md                 ← 单独导出的 26 张拍摄清单，照着拍
├── 操作手册.md                        ← 逐步敲命令的手册
├── code/
│   ├── task1_linux/
│   │   └── setup_lab.sh               ← 任务1：生成演示目录 ~/week2_lab
│   ├── task2_python/
│   │   ├── hello.py                   ← 任务2-1
│   │   └── sum.py                     ← 任务2-2
│   └── catkin_ws/src/beginner_tutorials/
│       ├── CMakeLists.txt             ← 末尾已启用 catkin_install_python
│       ├── package.xml
│       ├── README.md
│       ├── scripts/
│       │   ├── hello_ros.py           ← 任务4.3
│       │   ├── talker.py              ← 任务4.4 发布者
│       │   ├── listener.py            ← 任务4.4 订阅者（anonymous=True）
│       │   ├── listener_no_anon.py    ← 对照实验（无 anonymous）
│       │   └── draw_circle.py         ← 任务5.3 画圆
│       └── launch/
│           ├── talker_listener.launch
│           └── multi_turtle.launch    ← 附加题：sim1 / sim2 双乌龟
├── doc/
│   └── 徐麟越-组X-25020033-第2周.md    ← 实验报告（Markdown）
├── imgs/
│   └── 截图清单.md                    ← 只列清单，不含任何 PNG
└── tools/
    ├── check_env.sh                   ← 环境自检（任务3 截图素材）
    ├── install_ros_noetic_cn.sh       ← 国内镜像安装 ROS Noetic
    ├── install_turtlesim.sh           ← 单独安装小乌龟 + rqt 验证工具
    ├── self_check.sh                  ← 一键跑完本包所有交付前自检
    └── start_turtle.sh                ← 一键启动小乌龟（可加 --teleop）
```

---

## 三、两步就位（以 Ubuntu 20.04 为例）

```bash
# 1. 把包放到你家目录（路径按实际调整，替换 ~/Week2_final）
cp -r ~/Week2_final ~/Week2

# 2. 一次性自检（语法 / XML / 图片引用 / LF / shebang / 权限）
cd ~/Week2
chmod +x tools/self_check.sh
./tools/self_check.sh
```

想直接开小乌龟（自动处理 roscore，退出时只清理自己启动的进程）：

```bash
cd ~/Week2
chmod +x tools/start_turtle.sh
./tools/start_turtle.sh              # 只开仿真窗口
./tools/start_turtle.sh --teleop     # 同时开键盘控制，鼠标点中终端后按方向键

# 如果还没装小乌龟，先跑：
./tools/install_turtlesim.sh
```

按 `任务拆解与执行清单.md` 逐任务执行；每完成一项就按 `截图拍摄执行清单.md` 拍图。

---

## 四、两份命名规范冲突时怎么取舍

| 来源 | 要求 | 本包做法 |
|---|---|---|
| 《作业提交规范》 | 周文件夹 `姓名-组号-学号-周次`，内部 `code/ doc/ imgs/`，报告必须是 md | **主采用**：push 前把 `Week2_final` 改名为 `徐麟越-【待核对组号】-25020033-第2周` |
| Week2 任务书 | 新建 `Week2` 目录；草稿 `team_姓名_week2_draft.md`、最终 `team_姓名_week2_final.md` | 若老师坚持任务书叫法，保留 `Week2`，并 `cp doc/徐麟越-组X-25020033-第2周.md doc/team_徐麟越_week2_final.md` |

两者共同点：**必须是 Markdown、图片单独存、相对路径引用**——本包已满足（图片统一 `![](../imgs/xx.png)`）。

---

## 五、跑之前先认识的 6 个坑

1. `sudo rosdep init` 连不上 GitHub → 用 `tools/install_ros_noetic_cn.sh`（清华源 + gitee 镜像）。
2. 每个新终端都要 `source /opt/ros/noetic/setup.bash` 和 `source ~/catkin_ws/devel/setup.bash`，否则 `rosrun` 报 package not found。
3. Python 脚本必须 `chmod +x`，否则 `Couldn't find executable`。
4. shebang 必须是 `#!/usr/bin/env python3`；Noetic 没有 python2。
5. 画圆不动 / 走直线 → 5.2 的 `rostopic pub -r 2` 没停，先 `Ctrl+C`，再用 `rostopic info` 确认 Publishers。
6. 不带 `anonymous=True` 起第二个 listener，第一个会被 Master 注销——这正是任务 4.4 的考点。

---

## 六、提交

```bash
cd <你的仓库目录>
git add .
git commit -m "week2: linux/python/ros noetic + turtlesim"
git push
```

**别犯**：文件夹里再套一层同名文件夹；md 里写本地绝对路径；把报告交成 docx/pdf；用空白图片冒充截图。
