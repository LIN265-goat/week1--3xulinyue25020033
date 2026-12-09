#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 Week2 最终交付包（所有文件强制 LF、脚本可执行、不生成任何 PNG）。"""

from pathlib import Path
import os
import re

SRC = Path('/home/xvlinyue/WorkBuddy/2026-12-07-15-16-30/work/Week2')
ROOT = Path('/home/xvlinyue/WorkBuddy/2026-12-07-15-16-30/Week2_final')

if ROOT.exists():
    import shutil
    shutil.rmtree(ROOT)
ROOT.mkdir(parents=True)


def write(rel: str, text: str, executable: bool = False) -> Path:
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    if executable:
        os.chmod(p, 0o755)
    else:
        os.chmod(p, 0o644)
    return p


def read_src(rel: str) -> str:
    return (SRC / rel).read_text(encoding='utf-8').replace('\r\n', '\n').replace('\r', '\n')


def normalize(text: str) -> str:
    """把写死的实测值改成【待核对】占位，不编造任何机器相关数字。"""
    pairs = [
        ('第 X 组', '第【待核对组号】组'),
        ('2026-12-__', '【待核对完成日期】'),
        ('https://github.com/⟨用户名⟩/work_25020033', 'https://github.com/【待核对GitHub用户名】/work_25020033'),
        ('2195129106@qq.com', '【待核对GitHub注册邮箱】'),
        ('xvlinyue-FLMH-XX', '【待核对主机名】'),
        ('/dev/nvme0n1p10', '【待核对根分区设备名】'),
        ('5.15.0-139-generic（HWE）', '【待核对内核版本】'),
        ('5.15.0-139-generic', '【待核对内核版本】'),
        ('约 100 GB', '【待核对根分区容量】'),
        ('Ubuntu 20.04.6 LTS (Focal Fossa) amd64', 'Ubuntu 20.04 LTS (Focal) amd64【待核对小版本号】'),
        ('Ubuntu 20.04.6 LTS (Focal)', 'Ubuntu 20.04 LTS (Focal)【待核对小版本号】'),
        ('Python 3.8.10', 'Python 3.8【待核对小版本号】'),
        ('zh_CN.UTF-8', '【待核对语言环境】'),
        ('Asia/Shanghai', '【待核对时区】'),
        ('1767xxxxxx.xxxxxx', '【待核对ROS时间戳】'),
        ('1767xxxxxx.xx', '【待核对ROS时间戳】'),
        ('1767xxxxxx', '【待核对ROS时间戳】'),
        (':xxxxx/', ':【待核对端口】/'),
        ('pid [xxxx]', 'pid [【待核对PID】]'),
        ('code/../tools/install_ros_noetic_cn.sh', 'tools/install_ros_noetic_cn.sh'),
        ('两边时间戳对得上', '两边时间戳需核对【待核对ROS时间戳】后确认一致'),
    ]
    for a, b in pairs:
        text = text.replace(a, b)
    text = text.replace('| ✅ |', '| 待拍摄/待核对 |')
    return text


NOTICE = """> **交付状态说明（必读）**
> 本包**不包含任何 PNG 截图**。`imgs/` 目录里只有 `截图清单.md`；报告与手册中的 `![](../imgs/*.png)` 是**预定引用**，请你按清单实际拍摄后原样命名放入，缺图会在 GitHub 上显示为红叉，但**不要为了消红叉而放空白占位图**。
> 所有机器相关实测值（时间戳、PID、主机名、端口、内核、分区、小版本号）均标为 `【待核对…】`，请以你本人执行 `tools/check_env.sh` 的输出为准替换。
"""

# ---------------------------------------------------------------- 1. 代码文件
code_files = {
    'code/task1_linux/setup_lab.sh': ('code/task1_linux/setup_lab.sh', True),
    'code/task2_python/hello.py': ('code/task2_python/hello.py', True),
    'code/task2_python/sum.py': ('code/task2_python/sum.py', True),
    'code/catkin_ws/src/beginner_tutorials/CMakeLists.txt': ('code/catkin_ws/src/beginner_tutorials/CMakeLists.txt', False),
    'code/catkin_ws/src/beginner_tutorials/package.xml': ('code/catkin_ws/src/beginner_tutorials/package.xml', False),
    'code/catkin_ws/src/beginner_tutorials/README.md': ('code/catkin_ws/src/beginner_tutorials/README.md', False),
    'code/catkin_ws/src/beginner_tutorials/scripts/hello_ros.py': ('code/catkin_ws/src/beginner_tutorials/scripts/hello_ros.py', True),
    'code/catkin_ws/src/beginner_tutorials/scripts/talker.py': ('code/catkin_ws/src/beginner_tutorials/scripts/talker.py', True),
    'code/catkin_ws/src/beginner_tutorials/scripts/listener.py': ('code/catkin_ws/src/beginner_tutorials/scripts/listener.py', True),
    'code/catkin_ws/src/beginner_tutorials/scripts/listener_no_anon.py': ('code/catkin_ws/src/beginner_tutorials/scripts/listener_no_anon.py', True),
    'code/catkin_ws/src/beginner_tutorials/scripts/draw_circle.py': ('code/catkin_ws/src/beginner_tutorials/scripts/draw_circle.py', True),
    'code/catkin_ws/src/beginner_tutorials/launch/talker_listener.launch': ('code/catkin_ws/src/beginner_tutorials/launch/talker_listener.launch', False),
    'code/catkin_ws/src/beginner_tutorials/launch/multi_turtle.launch': ('code/catkin_ws/src/beginner_tutorials/launch/multi_turtle.launch', False),
    'tools/check_env.sh': ('tools/check_env.sh', True),
    'tools/install_ros_noetic_cn.sh': ('tools/install_ros_noetic_cn.sh', True),
}
for rel, (src_rel, exe) in code_files.items():
    content = normalize(read_src(src_rel))
    if rel.endswith('package.xml'):
        content = content.replace('2195129106@qq.com', '【待核对GitHub注册邮箱】')
    write(rel, content, executable=exe)

# ---------------------------------------------------------------- 2. 报告 / 手册 / 截图清单
report = normalize(read_src('doc/徐麟越-组X-25020033-第2周.md'))
# 在 HTML 注释之后插入交付状态说明
marker = '-->\n'
report = report.replace(marker, marker + '\n' + NOTICE + '\n', 1)
report = report.replace('## 一、本周任务', '## 一、本周任务（任务 → 提交物对照表见 1.2）', 1)
write('doc/徐麟越-组X-25020033-第2周.md', report)

manual = normalize(read_src('操作手册.md'))
manual = NOTICE + '\n' + manual
write('操作手册.md', manual)

manifest = read_src('imgs/截图清单.md')
manifest = NOTICE + '\n' + manifest
write('imgs/截图清单.md', manifest)

# ---------------------------------------------------------------- 3. README
readme = '''# Week2 交付包 · Linux 基础 + Python + ROS1 Noetic + Turtlesim

> 一套**能跑能交**的 Week2 成品：源码、命令、报告框架、截图清单、自检脚本都已就位。
> 你只需：**读占位符清单 → 按执行清单跑一遍并截图 → 跑自检 → push**。
> **注意：本包不含任何 PNG 截图**，只提供 `imgs/截图清单.md`；请看开头的交付状态说明。

---

## 一、交付前必须完成的 5 件事

| # | 要做什么 | 改哪里 | 不改的后果 |
|---|---|---|---|
| 1 | 用实际组号替换 `【待核对组号】`，并重命名文件夹与报告文件 | `doc/徐麟越-组X-25020033-第2周.md` 文件名、封面表格、`README.md` | 文件名不符合提交规范，可能扣分 |
| 2 | 核对姓名 / 学号 / 完成日期 / 仓库地址 | 报告封面表格 | 身份信息错误 |
| 3 | 把 `【待核对GitHub注册邮箱】` 换成你 GitHub 账号邮箱 | `code/catkin_ws/src/beginner_tutorials/package.xml` | 维护者信息对不上 |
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
    └── self_check.sh                  ← 一键跑完本包所有交付前自检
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

按 `任务拆解与执行清单.md` 逐任务执行；每完成一项就按 `imgs/截图清单.md` 拍图。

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
'''
write('README.md', readme)

# ---------------------------------------------------------------- 4. 占位符清单
placeholders = '''# 交付前必须替换的占位符清单

> 本清单与 `README.md` 第一节、`自检表.md` 最后一项配套。
> 规则：**实测数字一个都不许编造**，统一先写 `【待核对…】`，跑出真实结果后再替换。

| # | 占位符 / 待办 | 出现位置 | 替换成什么 | 怎么拿到真实值 | 不替换的后果 |
|---|---|---|---|---|---|
| 1 | `【待核对组号】` | 报告封面、`README.md`、文件夹名、报告文件名 | 实际组号，如 `3` | 找队长/老师确认 | 文件名不合规范，扣分 |
| 2 | `徐麟越` / `25020033` | 报告封面、文件名、`package.xml` maintainer 文本 | 你本人的姓名/学号 | 学生证/课程名单 | 身份错 |
| 3 | `【待核对完成日期】` | 报告封面 | 实际提交日期，如 `2026-12-09` | 日历 | 信息不全 |
| 4 | `【待核对GitHub用户名】` | 报告封面仓库地址 | 你的 GitHub 用户名 | 仓库 URL | 链接打不开 |
| 5 | `【待核对GitHub注册邮箱】` | `code/catkin_ws/src/beginner_tutorials/package.xml` 的 `<maintainer email=...>` | GitHub 账号邮箱 | `git config --global user.email` | 维护者信息对不上 |
| 6 | `【待核对主机名】` | 报告 2.4.2、2.6.2，操作手册预期输出 | `hostname` 的输出 | 终端执行 `hostname` | 编造主机名 |
| 7 | `【待核对端口】` | roscore / `rostopic info` 示例里的 URL 端口 | 实际随机端口 | `roscore` 启动日志 | 端口是运行时随机的，不能猜 |
| 8 | `【待核对PID】` | roscore 输出 `pid […]`、`kill -9 …` 示例 | 实际进程号 | `ps -ef | grep …` | PID 每次运行都变 |
| 9 | `【待核对ROS时间戳】` | talker/listener/hello_ros 的输出示例 | `rospy.get_time()` 的真实值 | 运行截图里读 | 时间戳是运行时钟，不能编 |
| 10 | `【待核对内核版本】` | 报告 2.1 环境表 | `uname -r` 的输出 | `uname -r` | 编造内核 |
| 11 | `【待核对根分区设备名】` / `【待核对根分区容量】` | 报告 2.1 环境表 | `df -h /` 的结果 | `df -h /` | 分区因人而异 |
| 12 | `【待核对小版本号】` / `【待核对语言环境】` / `【待核对时区】` | 报告 2.1 环境表 | `lsb_release -a`、`locale`、`timedatectl` 输出 | 对应命令 | 编造系统信息 |
| 13 | `imgs/01…26_*.png` | 报告所有图片引用 | **真实截图文件** | 按 `imgs/截图清单.md` 拍摄 | 报告全是红叉；禁止用空白图糊弄 |
| 14 | `~/Week2_final` / `~/Week2` | README、执行清单里的路径 | 你实际放置包的路径 | `pwd` | 命令复制过去跑不通 |
| 15 | `team_徐麟越_week2_final.md` / `team_徐麟越_week2_draft.md` | 仅在老师坚持任务书命名时需要 | 复制报告为这两个文件名 | `cp doc/徐麟越-组X-25020033-第2周.md doc/team_徐麟越_week2_final.md` | 找不到最终稿 |

## 替换后怎么验

```bash
# 1) 占位符应全部消失（本行无输出才算完成；【待核对…】是故意保留的示例时会命中，属正常）
grep -rn '【待核对' README.md doc/ 操作手册.md 任务拆解与执行清单.md code/ 2>/dev/null

# 2) 实测机器信息一键采集，拿它去替换上面第 6/7/10~12 项
cd tools && chmod +x check_env.sh && ./check_env.sh

# 3) 图片引用与清单必须一一对应（详见 自检表.md）
python3 -c "import re,pathlib,sys; r=pathlib.Path('.'); m=set(re.findall(r'[0-9]{2}_[a-z0-9_]+\\.png',(r/'imgs/截图清单.md').read_text())); f=set(re.findall(r'\\.\\./imgs/([0-9]{2}_[a-z0-9_]+\\.png)','\\n'.join(p.read_text() for p in r.rglob('*.md') if p.name!='全量文件内容.md'))); print('清单',len(m),'引用',len(f),'差集',sorted(m^f)); sys.exit(bool(m^f))"
```

> 第 1 条命令在**替换前**必然有输出；只有你确认某些 `【待核对…】` 就是要保留的“示例说明”时，才允许它继续命中。
'''
write('交付前占位符清单.md', placeholders)

# ---------------------------------------------------------------- 5. 自检表
selfcheck_doc = '''# 自检表（交付前逐项执行）

> 在交付包根目录执行。每条命令**独立可复制**；通过标准写在最后一列。
> 一键跑全部：`chmod +x tools/self_check.sh && ./tools/self_check.sh`

| # | 检查项 | 可执行验证命令 | 通过标准 |
|---|---|---|---|
| 1 | Python 语法（AST 解析，不生成 `__pycache__`） | `find . -name '*.py' -print0 \\| xargs -0 -n1 python3 -c "import ast,sys; ast.parse(open(sys.argv[1],encoding='utf-8').read()); print('OK',sys.argv[1])"` | 每个文件打印 `OK`，退出码 0 |
| 2 | XML 合法性（含 `.launch`） | `find . -type f \\( -name '*.xml' -o -name '*.launch' \\) -print0 \\| xargs -0 -n1 python3 -c "import sys,xml.etree.ElementTree as ET; ET.parse(sys.argv[1]); print('OK', sys.argv[1])"` | 每个文件打印 `OK`，无 ParseError |
| 3 | md 图片引用与清单一一对应 | `python3 -c "import re,pathlib,sys; r=pathlib.Path('.'); m=set(re.findall(r'[0-9]{2}_[a-z0-9_]+\\\\.png',(r/'imgs/截图清单.md').read_text())); f=set(re.findall(r'\\\\.\\\\./imgs/([0-9]{2}_[a-z0-9_]+\\\\.png)','\\\\n'.join(p.read_text() for p in r.rglob('*.md') if p.name!='全量文件内容.md'))); print('清单',len(m),'引用',len(f),'差集',sorted(m^f)); sys.exit(bool(m^f))"` | 输出 `清单 26 引用 26 差集 []`，退出码 0 |
| 4 | 行尾必须为 LF | `find . -type f \\( -name '*.py' -o -name '*.sh' -o -name '*.md' -o -name '*.xml' -o -name '*.launch' -o -name 'CMakeLists.txt' \\) -print0 \\| xargs -0 grep -lU $'\\r'` | **无输出**（有输出即存在 CRLF） |
| 5 | Python 脚本 shebang | `find code -name '*.py' -print0 \\| xargs -0 -I{} sh -c 'head -n1 "$1" \\| grep -qx "#!/usr/bin/env python3" \\|\\| echo "BAD $1"' _ {}` | 无 `BAD` 行 |
| 6 | 脚本可执行位 | `find code tools -type f \\( -name '*.py' -o -name '*.sh' \\) ! -perm -u+x -print` | 无输出 |
| 7 | shell 语法 | `find . -name '*.sh' -print0 \\| xargs -0 -n1 bash -n` | 无输出、退出码 0 |
| 8 | 没有伪造截图 | `find imgs -type f -name '*.png' -print` | 交付前**无输出**；拍完截图后才应有 26 行 |
| 9 | 占位符已替换 | `grep -rn '【待核对' README.md doc/ 操作手册.md 任务拆解与执行清单.md code/ 2>/dev/null` | 逐项确认后应无输出（若刻意保留示例说明，请能解释每一处） |
| 10 | 报告图片文件真实存在 | `python3 -c "import re,pathlib; r=pathlib.Path('.'); refs=set(re.findall(r'\\\\.\\\\./imgs/([0-9]{2}_[a-z0-9_]+\\\\.png)','\\\\n'.join(p.read_text() for p in r.rglob('*.md') if p.name!='全量文件内容.md'))); miss=[x for x in refs if not (r/'imgs'/x).exists()]; print('引用',len(refs),'缺失',len(miss),miss)"` | 拍图前会报 26 个缺失（预期）；拍图后应为 `引用 26 缺失 0 []` |
| 11 | CMakeLists 已注册 Python 节点 | `grep -n 'catkin_install_python' code/catkin_ws/src/beginner_tutorials/CMakeLists.txt` | 至少命中 1 行 |
| 12 | 包依赖齐全 | `grep -E '<depend>|<exec_depend>' code/catkin_ws/src/beginner_tutorials/package.xml` | 能看到 `rospy`、`std_msgs`、`geometry_msgs`、`turtlesim` |

## 使用顺序建议

1. 先跑 1、2、4、5、6、7、11、12——这些是**静态检查**，现在就必须全过。
2. 跑 3——验证「报告引用」与「截图清单」名字完全一致（此时图片文件可以不存在）。
3. 拍完 26 张图后跑 8、10——确认文件名没写错、图真的在 `imgs/`。
4. 最后跑 9——确认所有 `【待核对…】` 都已按真实结果替换。
'''
write('自检表.md', selfcheck_doc)

# ---------------------------------------------------------------- 6. self_check.sh
selfcheck_sh = r'''#!/usr/bin/env bash
# Week2 交付包一键自检；只读、不修改源码。
# 用法：chmod +x tools/self_check.sh && ./tools/self_check.sh
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

PASS=0; FAIL=0
ok()   { printf '  [ OK ] %s\n' "$*"; PASS=$((PASS+1)); }
bad()  { printf '  [FAIL] %s\n' "$*"; FAIL=$((FAIL+1)); }
warn() { printf '  [INFO] %s\n' "$*"; }
head1() { printf '\n=== %s ===\n' "$*"; }

head1 "1. Python 语法（AST 解析，不产生 __pycache__）"
if find . -name '*.py' -print0 | xargs -0 -n1 python3 -c "import ast,sys; ast.parse(open(sys.argv[1],encoding='utf-8').read())"; then ok "所有 .py 语法通过"; else bad "存在语法错误"; fi

head1 "2. XML / launch 合法性"
if python3 -c "import pathlib,xml.etree.ElementTree as ET; fs=[p for p in pathlib.Path('.').rglob('*') if p.is_file() and p.suffix in ('.xml','.launch')]; [ET.parse(p) for p in fs]; print('  XML/launch 文件数', len(fs))"; then
    ok "XML/launch 全部合法"
else
    bad "XML/launch 有不合法文件"
fi

head1 "3. md 图片引用 ↔ 截图清单"
if python3 -c "import re,pathlib,sys; r=pathlib.Path('.'); m=set(re.findall(r'[0-9]{2}_[a-z0-9_]+\.png',(r/'imgs/截图清单.md').read_text())); f=set(re.findall(r'\.\./imgs/([0-9]{2}_[a-z0-9_]+\.png)','\n'.join(p.read_text() for p in r.rglob('*.md') if p.name!='全量文件内容.md'))); print('  清单',len(m),'引用',len(f),'差集',sorted(m^f)); sys.exit(bool(m^f))"; then
    ok "引用与清单一一对应"
else
    bad "引用与清单不一致"
fi

head1 "4. 行尾 LF"
crlf=$(find . -type f \( -name '*.py' -o -name '*.sh' -o -name '*.md' -o -name '*.xml' -o -name '*.launch' -o -name 'CMakeLists.txt' \) -print0 | xargs -0 grep -lU $'\r' || true)
if [ -z "$crlf" ]; then ok "全部为 LF"; else bad "发现 CRLF: $crlf"; fi

head1 "5. Python shebang"
bad_shebang=$(find code -name '*.py' -print0 | xargs -0 -I{} sh -c 'head -n1 "$1" | grep -qx "#!/usr/bin/env python3" || echo "$1"' _ {} || true)
if [ -z "$bad_shebang" ]; then ok "全部为 #!/usr/bin/env python3"; else bad "shebang 错误: $bad_shebang"; fi

head1 "6. 脚本可执行位"
noexec=$(find code tools -type f \( -name '*.py' -o -name '*.sh' \) ! -perm -u+x -print)
if [ -z "$noexec" ]; then ok "全部可执行"; else bad "缺少 +x: $noexec"; fi

head1 "7. shell 语法"
if find . -name '*.sh' -print0 | xargs -0 -n1 bash -n; then ok "bash -n 通过"; else bad "shell 语法错误"; fi

head1 "8. 截图状态（交付前应为 0）"
n_png=$(find imgs -type f -name '*.png' | wc -l)
echo "  imgs/*.png 数量 = $n_png （拍图前为 0 是正确状态）"
ok "已报告截图状态"

head1 "9. 占位符扫描（交付前保留是正常状态）"
ph=$(grep -rn '【待核对' README.md doc/ 操作手册.md 任务拆解与执行清单.md code/ 2>/dev/null || true)
if [ -z "$ph" ]; then ok "占位符已全部替换"; else echo "$ph" | head -n 5; warn "仍有占位符（交付前属正常；替换完再跑本项应无输出）"; fi

head1 "10. 报告引用的图片是否真实存在"
python3 -c "import re,pathlib; r=pathlib.Path('.'); refs=set(re.findall(r'\.\./imgs/([0-9]{2}_[a-z0-9_]+\.png)','\n'.join(p.read_text() for p in r.rglob('*.md') if p.name!='全量文件内容.md'))); miss=[x for x in refs if not (r/'imgs'/x).exists()]; print('  引用',len(refs),'缺失',len(miss))"
echo "  （拍图前缺失 26 属正常；拍图后必须为 0）"
ok "已报告图片存在状态"

head1 "11. CMakeLists 注册 Python 节点"
grep -n 'catkin_install_python' code/catkin_ws/src/beginner_tutorials/CMakeLists.txt >/dev/null && ok "已启用" || bad "未启用"

head1 "12. package.xml 依赖"
for dep in rospy std_msgs geometry_msgs turtlesim; do
    grep -q "$dep" code/catkin_ws/src/beginner_tutorials/package.xml && ok "$dep 已声明" || bad "$dep 缺失"
done

printf '\n========== 汇总：%d 通过 / %d 失败 ==========\n' "$PASS" "$FAIL"
[ "$FAIL" -eq 0 ]
'''
write('tools/self_check.sh', selfcheck_sh, executable=True)

# ---------------------------------------------------------------- 7. 任务拆解与执行清单
def block(rel: str, lang: str = '') -> str:
    content = (ROOT / rel).read_text(encoding='utf-8').rstrip('\n')
    return '```' + lang + '\n' + content + '\n```\n'

taskdoc = '''# Week2 任务拆解与执行清单（源码 + 命令 + 预期输出 + 截图验收点）

> 按任务书第三、四节拆解。**每一个任务都给：任务 → 提交物、完整源码、逐条可复制命令、预期输出、这张截图要拍到什么才算做对。**
> 所有动态实测值一律写 `【待核对…】`，不许编造；本包不含 PNG，只给截图清单。

---

## 0. 任务 → 提交物总表

| 任务 | 书上的要求 | 本包提交物 | 对应截图 |
|---|---|---|---|
| 任务 1 | Linux 基础命令：文件管理、`grep -rn`、apt+dpkg、ps+kill | `code/task1_linux/setup_lab.sh` + 报告 2.2 | `01`–`04` |
| 任务 2 | Python：`hello.py`、`sum.py` 两次求和 | `code/task2_python/hello.py`、`sum.py` + 报告 2.3 两组记录 | `05`–`07` |
| 任务 3 | ROS1 安装验证：roscore / rosnode / 环境变量 | `tools/check_env.sh`、`tools/install_ros_noetic_cn.sh` + 报告 2.4 | `08`–`10` |
| 任务 4 | catkin 工作空间、功能包、HelloWorld、talker/listener、一句话说明 | `code/catkin_ws/src/beginner_tutorials/` 全部源码 + 报告 2.5 | `11`–`16` |
| 任务 5 | turtlesim：键盘、话题、Python 画圆 | `scripts/draw_circle.py` + 报告 2.6 话题表 | `17`–`22` |
| 附加题（选做） | 双乌龟 launch + rqt_graph + rqt_plot | `launch/multi_turtle.launch` + 报告 2.7 | `23`–`26` |

> 命名冲突处理见 `README.md` 第四节；push 前把文件夹改成 `姓名-组号-学号-第2周`，或按老师要求另存 `team_姓名_week2_final.md`。

---

## 任务 1：Linux 基础命令练习

### 1.1 提交物

`code/task1_linux/setup_lab.sh`（一键造演示目录）+ 4 张终端截图 + 报告 2.2 的命令解释。

### 1.2 完整源码

**`code/task1_linux/setup_lab.sh`**

''' + block('code/task1_linux/setup_lab.sh', 'bash') + '''
### 1.3 逐条可复制命令

```bash
# (a) 先造演示目录
cd ~/Week2/code/task1_linux
chmod +x setup_lab.sh
./setup_lab.sh

# (b) 创建 / 复制 / 移动 / 删除
cd ~
mkdir -p week2_lab/demo && cd week2_lab/demo
touch a.txt b.txt
echo "hello ros" > a.txt
ls -l
cp a.txt c.txt
mv c.txt d.txt
mkdir -p sub
mv d.txt sub/
ls -R .
rm b.txt
ls -l

# (c) grep -rn（要能证明 -r 进了子目录、-n 带行号）
cd ~/week2_lab
grep -rn "ros" .

# (d) apt 安装 + dpkg 验证
sudo apt update
sudo apt install -y tree
dpkg -l | grep tree
tree ~/week2_lab

# (e) ps + kill
sleep 600 &
ps -ef | grep sleep
# 从上面第二列取真实 PID，替换【待核对PID】后执行：
kill -9 【待核对PID】
ps -ef | grep sleep
```

### 1.4 预期输出

```
# grep -rn 关键行
./demo/a.txt:1:hello ros
./demo/sub/inner.txt:1:ros in sub dir        ← 有这一行才证明 -r 生效；:1: 证明 -n 生效

# dpkg -l | grep tree 关键行（第二列状态为 ii）
ii  tree  【待核对版本】  amd64  display directory contents

# ps -ef | grep sleep（PID 每台机器不同）
xvlinyue  【待核对PID】  ...  sleep 600
# kill 之后同一条命令不再出现 sleep 600（grep 自身那行不算）
```

### 1.5 截图要拍到什么才算做对

| 截图文件 | 必须同屏出现 |
|---|---|
| `imgs/01_linux_file_ops.png` | `touch`/`cp`/`mv`/`rm` 命令 + `ls -R` 显示 `sub/d.txt` + 最后 `ls -l` 里 `b.txt` 已消失 |
| `imgs/02_linux_grep_rn.png` | `grep -rn "ros" .` 整行 + 子目录命中 `./demo/sub/inner.txt:1:`（证明 `-r`）+ 行号 `:1:`（证明 `-n`） |
| `imgs/03_apt_install_tree.png` | `apt install tree` 命令 + `dpkg -l | grep tree` 的 `ii` 状态 + `tree` 目录输出 |
| `imgs/04_ps_kill.png` | 第一次 `ps -ef | grep sleep` 有 `sleep 600`、中间 `kill -9 【待核对PID】`、第二次 `ps` 里它没了 |

---

## 任务 2：Python 基础编程练习

### 2.1 提交物

`hello.py`、`sum.py` 两个源文件 + 2 张运行截图 + 报告里两组输入/输出记录。

### 2.2 完整源码

**`code/task2_python/hello.py`**

''' + block('code/task2_python/hello.py', 'python') + '''
**`code/task2_python/sum.py`**

''' + block('code/task2_python/sum.py', 'python') + '''
### 2.3 逐条可复制命令

```bash
mkdir -p ~/week2_lab/task2
cp ~/Week2/code/task2_python/hello.py ~/week2_lab/task2/
cp ~/Week2/code/task2_python/sum.py   ~/week2_lab/task2/
cd ~/week2_lab/task2

chmod +x hello.py sum.py
python3 hello.py

python3 sum.py
# 依次输入：2 ↵  3 ↵

python3 sum.py
# 依次输入：-2 ↵  5 ↵
```

### 2.4 预期输出

```
$ python3 hello.py
Hello, Python!

$ python3 sum.py
请输入第一个整数：2
请输入第二个整数：3
两数之和为： 5

$ python3 sum.py
请输入第一个整数：-2
请输入第二个整数：5
两数之和为： 3
```

### 2.5 截图要拍到什么才算做对

| 截图文件 | 必须同屏出现 |
|---|---|
| `imgs/05_python_hello.png` | `cat hello.py` 的 `print("Hello, Python!")` + `python3 hello.py` 命令 + 输出 `Hello, Python!` |
| `imgs/06_python_sum_case1.png` | `python3 sum.py`、输入 `2` 与 `3` 两行、输出 `5` |
| `imgs/07_python_sum_case2.png` | `python3 sum.py`、输入 `-2` 与 `5` 两行、输出 `3`（负号清晰） |

---

## 任务 3：ROS1 Noetic 安装验证

### 3.1 提交物

`tools/check_env.sh`、`tools/install_ros_noetic_cn.sh` + 3 张截图 + 报告 2.4。

### 3.2 完整源码

**`tools/check_env.sh`**

''' + block('tools/check_env.sh', 'bash') + '''
**`tools/install_ros_noetic_cn.sh`**

''' + block('tools/install_ros_noetic_cn.sh', 'bash') + '''
### 3.3 逐条可复制命令

```bash
cd ~/Week2/tools
chmod +x check_env.sh install_ros_noetic_cn.sh
./check_env.sh                       # 若没有 ROS，先跑下一行
./install_ros_noetic_cn.sh           # Ubuntu 20.04/focal 专用；已装会跳过安装

# 重开终端（或 source ~/.bashrc）后：
roscore                              # 终端 A，保持运行

# 终端 B：
source /opt/ros/noetic/setup.bash
rosnode list
printenv | grep ROS
rosversion -d
```

### 3.4 预期输出

```
# roscore
started roslaunch server http://【待核对主机名】:【待核对端口】/
ROS_MASTER_URI=http://localhost:11311
process[master]: started with pid [【待核对PID】]
process[rosout-1]: started with pid [【待核对PID】]
started core service [/rosout]

# rosnode list
/rosout

# printenv | grep ROS（关键行）
ROS_DISTRO=noetic
ROS_VERSION=1
ROS_PYTHON_VERSION=3
ROS_MASTER_URI=http://localhost:11311
ROS_PACKAGE_PATH=/opt/ros/noetic/share
ROS_ROOT=/opt/ros/noetic/share/ros
```

### 3.5 截图要拍到什么才算做对

| 截图文件 | 必须同屏出现 |
|---|---|
| `imgs/08_roscore.png` | `roscore` 命令 + `ROS_MASTER_URI=http://localhost:11311` + `started core service [/rosout]` |
| `imgs/09_rosnode_list.png` | `rosnode list` 命令 + 输出至少含 `/rosout` |
| `imgs/10_ros_env.png` | `printenv | grep ROS`（或 `check_env.sh`）输出中 5 个以上 `ROS_*` 变量，含 `ROS_DISTRO=noetic` |

---

## 任务 4：catkin 工作空间与功能包

### 4.1 提交物

`beginner_tutorials` 包全部源码（CMakeLists.txt、package.xml、5 个 Python 节点、2 个 launch）+ 6 张截图 + 一句话说明。

### 4.2 完整源码

**`code/catkin_ws/src/beginner_tutorials/CMakeLists.txt`**

''' + block('code/catkin_ws/src/beginner_tutorials/CMakeLists.txt', 'cmake') + '''
**`code/catkin_ws/src/beginner_tutorials/package.xml`**

''' + block('code/catkin_ws/src/beginner_tutorials/package.xml', 'xml') + '''
**`scripts/hello_ros.py`**

''' + block('code/catkin_ws/src/beginner_tutorials/scripts/hello_ros.py', 'python') + '''
**`scripts/talker.py`**

''' + block('code/catkin_ws/src/beginner_tutorials/scripts/talker.py', 'python') + '''
**`scripts/listener.py`**

''' + block('code/catkin_ws/src/beginner_tutorials/scripts/listener.py', 'python') + '''
**`scripts/listener_no_anon.py`**（对照实验）

''' + block('code/catkin_ws/src/beginner_tutorials/scripts/listener_no_anon.py', 'python') + '''
**`launch/talker_listener.launch`**

''' + block('code/catkin_ws/src/beginner_tutorials/launch/talker_listener.launch', 'xml') + '''
### 4.3 逐条可复制命令

```bash
# (a) 工作空间
mkdir -p ~/catkin_ws/src
cd ~/catkin_ws/src && catkin_init_workspace
cd ~/catkin_ws && catkin_make
source devel/setup.bash

# (b) 功能包：把本包源码覆盖进去
cd ~/catkin_ws/src
catkin_create_pkg beginner_tutorials rospy std_msgs geometry_msgs
cp ~/Week2/code/catkin_ws/src/beginner_tutorials/package.xml .
cp ~/Week2/code/catkin_ws/src/beginner_tutorials/CMakeLists.txt .
cp -r ~/Week2/code/catkin_ws/src/beginner_tutorials/scripts/* scripts/
cp -r ~/Week2/code/catkin_ws/src/beginner_tutorials/launch/*  launch/
chmod +x scripts/*.py
cd ~/catkin_ws && catkin_make && source devel/setup.bash
tree -L 2 src/beginner_tutorials

# (c) HelloWorld
rosrun beginner_tutorials hello_ros.py

# (d) talker / listener：三个终端
# 终端 A: roscore
# 终端 B: source /opt/ros/noetic/setup.bash && source ~/catkin_ws/devel/setup.bash
#         rosrun beginner_tutorials talker.py
# 终端 C: source /opt/ros/noetic/setup.bash && source ~/catkin_ws/devel/setup.bash
#         rosrun beginner_tutorials listener.py
cat -n ~/catkin_ws/src/beginner_tutorials/CMakeLists.txt | tail -20

# (e) 通信图
rqt_graph

# (f) 一句话说明的对照实验
# 终端 D：再开一个 listener.py  → 两个共存
# 终端 D：Ctrl+C 后改跑 rosrun beginner_tutorials listener_no_anon.py
# 终端 E：再跑一次 listener_no_anon.py → 终端 D 被注销退出
rosnode list
```

### 4.4 预期输出

```
# catkin_make 结尾
-- Configuring done
-- Generating done
-- Build files have been written to: /home/【待核对用户名】/catkin_ws/build

# rosrun beginner_tutorials hello_ros.py
[INFO] [【待核对ROS时间戳】]: ===== Hello ROS! =====
[INFO] [【待核对ROS时间戳】]: 节点名       : /hello_ros_node
[INFO] [【待核对ROS时间戳】]: Python 版本  : Python 3.8【待核对小版本号】
[INFO] [【待核对ROS时间戳】]: Master 地址  : http://localhost:11311
HelloWorld 节点执行完毕（进程正常退出）

# talker（持续 10 Hz）
[INFO] [【待核对ROS时间戳】]: hello world 【待核对ROS时间戳】

# listener（持续）
[INFO] [【待核对ROS时间戳】]: I heard: [hello world 【待核对ROS时间戳】]

# 两个 listener 带 anonymous=True
/rosout
/talker_【待核对时间戳后缀】
/listener_【待核对时间戳后缀】
/listener_【待核对时间戳后缀】

# 两个 listener_no_anon.py：只剩一个 /listener，先启动的那个收到 shutdown 请求后退出
```

### 4.5 截图要拍到什么才算做对

| 截图文件 | 必须同屏出现 |
|---|---|
| `imgs/11_catkin_make.png` | `catkin_make` 结尾 `Configuring done` / `Generating done` / `Build files have been written to` |
| `imgs/12_pkg_structure.png` | `tree -L 2` 里能看到 `scripts/`、`launch/`、`CMakeLists.txt`、`package.xml` |
| `imgs/13_hello_ros_run.png` | `rosrun beginner_tutorials hello_ros.py` 命令 + 4 条 `[INFO]` + 最后一行 `print` |
| `imgs/14_cmakelists_install_python.png` | `cat -n ... | tail -20` 显示的 `catkin_install_python(PROGRAMS ... DESTINATION ...)` 整段，带行号 |
| `imgs/15_talker_listener_run.png` | talker 终端 `hello world …` 与 listener 终端 `I heard: [hello world …]` 同屏，时间戳【待核对】一致 |
| `imgs/16_rqt_graph_chatter.png` | rqt_graph 选 `Nodes/Topics (all)`，能看到 `talker → /chatter → listener` 链路 |

**一句话说明（必须写进报告）**：删掉 `anonymous=True` 后两个 listener 都注册为 `/listener`，Master 把先注册的覆盖注销，第一个收到 shutdown 请求后退出，只剩一个在收；加上 `anonymous=True` 后节点名带唯一后缀，两个可以同时存活。

---

## 任务 5：Turtlesim 小乌龟基础

### 5.1 提交物

`scripts/draw_circle.py` + 6 张截图 + 报告里速度话题与消息类型表格。

### 5.2 完整源码

**`scripts/draw_circle.py`**

''' + block('code/catkin_ws/src/beginner_tutorials/scripts/draw_circle.py', 'python') + '''
### 5.3 逐条可复制命令

```bash
# (a) 键盘控制：终端 A 已有 roscore
rosrun turtlesim turtlesim_node          # 终端 B
rosrun turtle_teleop_key                 # 终端 C（保持焦点，方向键控制）
# Ctrl+C 退出 teleop，保留仿真窗口

# (b) 查话题、查类型
rostopic list | grep turtle
rostopic info /turtle1/cmd_vel

# (c) 终端发指令（-r 2 持续发）
rostopic pub -r 2 /turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'
# 看乌龟走一段后 Ctrl+C —— 必须停干净！

# (d) Python 画圆
source /opt/ros/noetic/setup.bash && source ~/catkin_ws/devel/setup.bash
rosrun beginner_tutorials draw_circle.py
# 调半径：rosrun beginner_tutorials draw_circle.py _linear_speed:=1.0 _angular_speed:=0.5
# 排查是否还有别的发布者：rostopic info /turtle1/cmd_vel
```

### 5.4 预期输出

```
# rostopic list | grep turtle
/turtle1/cmd_vel
/turtle1/color_sensor
/turtle1/pose

# rostopic info /turtle1/cmd_vel
Type: geometry_msgs/Twist
Publishers:
 * /teleop_turtle (http://【待核对主机名】:【待核对端口】/)
Subscribers:
 * /turtlesim (http://【待核对主机名】:【待核对端口】/)

# rostopic pub -r 2 ...
publishing and latching message. Press ctrl-C to terminate

# draw_circle.py
[INFO] [【待核对ROS时间戳】]: 开始画圆: topic=/turtle1/cmd_vel, v=1.00 m/s, w=1.00 rad/s → 半径 ≈ 1.00 m
```

固定结论（不是实测值，可直接写）：速度话题完整名称 `/turtle1/cmd_vel`；消息类型 `geometry_msgs/Twist`；画圆半径 `r = v/ω = 1.0 m`；周期 `T = 2π/ω ≈ 6.28 s`。

### 5.5 截图要拍到什么才算做对

| 截图文件 | 必须同屏出现 |
|---|---|
| `imgs/17_turtlesim_teleop.png` | 仿真窗口（乌龟已走出痕迹）+ `turtle_teleop_key` 终端的 `Reading from keyboard` |
| `imgs/18_rostopic_info.png` | `Type: geometry_msgs/Twist` + `Subscribers: /turtlesim` |
| `imgs/19_rostopic_pub_cmd.png` | 完整 `rostopic pub -r 2 … geometry_msgs/Twist '{…}'` 命令，长命令不折行 |
| `imgs/20_turtle_straight_track.png` | 乌龟撞墙前留下的直线轨迹 |
| `imgs/21_draw_circle_run.png` | `rosrun … draw_circle.py` 命令 + 含 `半径 ≈ 1.00 m` 的启动日志 |
| `imgs/22_turtle_circle_track.png` | 画满一圈、起点终点基本重合的完整圆 |

---

## 附加题（选做）：多乌龟 launch + rqt_graph + rqt_plot

### A.1 提交物

`launch/multi_turtle.launch` + 4 张截图 + 报告「附加题」小节（命名空间与话题表、单独控制验证法）。

### A.2 完整源码

**`launch/multi_turtle.launch`**

''' + block('code/catkin_ws/src/beginner_tutorials/launch/multi_turtle.launch', 'xml') + '''
### A.3 逐条可复制命令

```bash
roslaunch beginner_tutorials multi_turtle.launch
rostopic list | grep cmd_vel

# 只让 sim1 转圈（sim2 应完全不动）
rostopic pub -r 2 /sim1/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.6}}'
# 另一个终端让 sim2 反向转
rostopic pub -r 2 /sim2/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: -0.6}}'

rqt_graph
rqt_plot /sim1/turtle1/cmd_vel/linear/x
```

### A.4 预期输出

```
/sim1/turtle1/cmd_vel
/sim2/turtle1/cmd_vel
```

两个窗口背景色不同；`rqt_graph` 里两条链路 `rostopic_xxx → /sim1/turtle1/cmd_vel → /sim1/turtlesim` 与 sim2 那条**互不相交**；`rqt_plot` 曲线贴在 `1.0` 附近（采样毛刺属正常）。

### A.5 截图要拍到什么才算做对

| 截图文件 | 必须同屏出现 |
|---|---|
| `imgs/23_multi_turtle_launch.png` | `roslaunch` 命令 + **两个**仿真窗口（背景色不同） |
| `imgs/24_multi_turtle_pub.png` | 分别向 `/sim1/...`、`/sim2/...` 发指令的两条命令 + 两只乌龟各自运动 |
| `imgs/25_rqt_graph_multi.png` | 两条不相交链路，能看清 `/sim1/` 与 `/sim2/` 前缀 |
| `imgs/26_rqt_plot_cmd_vel.png` | `/sim1/turtle1/cmd_vel/linear/x` 曲线贴近 1.0，横轴为时间 |

> 报告「附加题」小节必须写：命名空间 `sim1`/`sim2`，速度话题 `/sim1/turtle1/cmd_vel`、`/sim2/turtle1/cmd_vel`，以及「只给其中一个话题发指令、另一只不动」就是单独控制的验证方法。
'''
write('任务拆解与执行清单.md', taskdoc)

# ---------------------------------------------------------------- 7b. 单独导出的拍摄执行清单
shoot_guide = '''# Week2 截图拍摄执行清单（照着拍，26 张）

> 这是从 `imgs/截图清单.md` 单独导出的**拍摄版**：按顺序拍，一张一行，拍完把 `- [ ]` 改成 `- [x]`。
> 本包**不含任何 PNG**；不要拿空白图、示意图或别的同学的图充数。文件名必须与下表完全一致（英文+数字+下划线，PNG 格式）。
> 所有 PID / 端口 / 时间戳 / 主机名按你**真实画面**来，文档里的 `【待核对…】` 只是提醒，不要照抄。

## 拍摄前 3 件事

1. 终端拉宽、字号调大：长命令（如 `rostopic pub`）不要折行，否则截图看不清。
2. 每个新终端先 `source /opt/ros/noetic/setup.bash && source ~/catkin_ws/devel/setup.bash`。
3. 截图工具随意：系统 `Print Screen` / `Shift+Print` 选区，或 `gnome-screenshot -a -f imgs/01_linux_file_ops.png`。统一存进 `imgs/`。

## 通用验收规则

- **命令 + 输出同屏**；只截输出等于没证明你敲了什么。
- 前后对比类（01、04）必须在一张图里看到“之前”和“之后”。
- 参数验真类（02、16、18、25）必须拍到关键路径或前缀，如 `./demo/sub/inner.txt:1:`、`/chatter`、`geometry_msgs/Twist`、`/sim1/`。
- 动态值不要求和示例一致，但必须真实、清晰；拍完按画面把报告里的 `【待核对…】` 换掉。

---

## 任务 1：Linux 基础命令（4 张）

- [ ] **`01_linux_file_ops.png`**
  - 触发：`cd ~/week2_lab/demo` 后依次 `touch a.txt b.txt` → `cp a.txt c.txt` → `mv c.txt d.txt` → `mv d.txt sub/` → `ls -R .` → `rm b.txt` → `ls -l`
  - 画面必须有：`touch`/`cp`/`mv`/`rm` 命令本身；`ls -R` 里出现 `sub/d.txt`；最后 `ls -l` 里 `b.txt` 已消失
  - 验真：能看出是**同一目录连续操作**，不是拼图

- [ ] **`02_linux_grep_rn.png`**
  - 触发：`cd ~/week2_lab && grep -rn "ros" .`
  - 画面必须有：完整命令；`./demo/a.txt:1:hello ros`；`./demo/sub/inner.txt:1:ros in sub dir`
  - 验真：子目录那条命中证明 `-r`；`:1:` 行号证明 `-n`

- [ ] **`03_apt_install_tree.png`**
  - 触发：`sudo apt install -y tree` → `dpkg -l | grep tree` → `tree ~/week2_lab`
  - 画面必须有：安装命令；`dpkg -l` 那行状态是 `ii`；`tree` 输出的目录树
  - 验真：`ii` 表示 desired=install、status=installed

- [ ] **`04_ps_kill.png`**
  - 触发：`sleep 600 &` → `ps -ef | grep sleep` → `kill -9 【待核对PID】` → 再 `ps -ef | grep sleep`
  - 画面必须有：第一次 `sleep 600` 进程；中间 `kill -9` 命令；第二次查询里它没了
  - 验真：别把 `grep --color=auto sleep` 那行当成目标进程

## 任务 2：Python 基础（3 张）

- [ ] **`05_python_hello.png`**
  - 触发：`cat hello.py` → `python3 hello.py`
  - 画面必须有：`print("Hello, Python!")` 源码；运行命令；输出 `Hello, Python!`
  - 验真：源码里 shebang 是 `#!/usr/bin/env python3`

- [ ] **`06_python_sum_case1.png`**
  - 触发：`python3 sum.py`，依次输入 `2`、`3`
  - 画面必须有：运行命令；两次输入提示；`两数之和为： 5`
  - 验真：能看出是两次 `input()`，不是直接打印 5

- [ ] **`07_python_sum_case2.png`**
  - 触发：`python3 sum.py`，依次输入 `-2`、`5`
  - 画面必须有：运行命令；负号 `-2` 清晰；`两数之和为： 3`
  - 验真：负号没被截掉或看成连字符

## 任务 3：ROS1 安装验证（3 张）

- [ ] **`08_roscore.png`**
  - 触发：`roscore`
  - 画面必须有：命令；`ROS_MASTER_URI=http://localhost:11311`；`started core service [/rosout]`
  - 验真：`http://【待核对主机名】:【待核对端口】/` 按真实画面读

- [ ] **`09_rosnode_list.png`**
  - 触发：新终端 `source /opt/ros/noetic/setup.bash` → `rosnode list`
  - 画面必须有：命令；输出至少含 `/rosout`
  - 验真：若起过别的节点会多几行，属正常

- [ ] **`10_ros_env.png`**
  - 触发：`printenv | grep ROS`（或 `tools/check_env.sh` 的环境变量段）
  - 画面必须有：5 个以上 `ROS_*` 变量，含 `ROS_DISTRO=noetic`、`ROS_MASTER_URI`、`ROS_PACKAGE_PATH`
  - 验真：与第 0 步环境自检那张重复时，直接用同一张，不要重复拍

## 任务 4：catkin 工作空间与功能包（6 张）

- [ ] **`11_catkin_make.png`**
  - 触发：`cd ~/catkin_ws && catkin_make`
  - 画面必须有：结尾 `-- Configuring done`、`-- Generating done`、`Build files have been written to: ...`
  - 验真：确认是在工作空间**根目录**跑的

- [ ] **`12_pkg_structure.png`**
  - 触发：`tree -L 2 src/beginner_tutorials`
  - 画面必须有：`scripts/`、`launch/`、`CMakeLists.txt`、`package.xml`
  - 验真：能看到 `scripts/` 下 5 个 `.py`

- [ ] **`13_hello_ros_run.png`**
  - 触发：`rosrun beginner_tutorials hello_ros.py`
  - 画面必须有：命令；4 条 `[INFO]`（`===== Hello ROS! =====`、节点名、Python 版本、Master 地址）；最后一行 `print` 输出
  - 验真：`loginfo` 带 `[INFO]`、`print` 不带，能区分两种输出

- [ ] **`14_cmakelists_install_python.png`**
  - 触发：`cat -n ~/catkin_ws/src/beginner_tutorials/CMakeLists.txt | tail -20`
  - 画面必须有：带行号的 `catkin_install_python(PROGRAMS ... DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION})` 整段
  - 验真：能看到列出的 5 个脚本名

- [ ] **`15_talker_listener_run.png`**
  - 触发：终端 A `roscore`；B `rosrun beginner_tutorials talker.py`；C `rosrun beginner_tutorials listener.py`
  - 画面必须有：talker 窗口 `hello world …` 与 listener 窗口 `I heard: [hello world …]` 同屏
  - 验真：两边时间戳【待核对】应能对应上

- [ ] **`16_rqt_graph_chatter.png`**
  - 触发：`rqt_graph`，左上角选 `Nodes/Topics (all)`
  - 画面必须有：`talker → /chatter → listener` 链路；节点名带 `_时间戳_随机数` 后缀
  - 验真：看到 `/chatter` 这个话题名，不是别的名字

## 任务 5：Turtlesim（6 张）

- [ ] **`17_turtlesim_teleop.png`**
  - 触发：`rosrun turtlesim turtlesim_node` + `rosrun turtle_teleop_key`，鼠标点中 teleop 终端按方向键
  - 画面必须有：仿真窗口（乌龟已走出痕迹）；teleop 终端的 `Reading from keyboard`
  - 验真：有运动痕迹，证明真控制过，不是刚启动的空窗口

- [ ] **`18_rostopic_info.png`**
  - 触发：`rostopic info /turtle1/cmd_vel`
  - 画面必须有：`Type: geometry_msgs/Twist`；`Subscribers:` 里有 `/turtlesim`
  - 验真：看清是 turtlesim **订阅** cmd_vel

- [ ] **`19_rostopic_pub_cmd.png`**
  - 触发：`rostopic pub -r 2 /turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'`
  - 画面必须有：完整命令不折行；`publishing and latching message` 提示
  - 验真：`-r 2` 和消息类型 `geometry_msgs/Twist` 都在画面里

- [ ] **`20_turtle_straight_track.png`**
  - 触发：上条 `rostopic pub` 发布期间，乌龟撞墙前截图
  - 画面必须有：清晰的直线轨迹
  - 验真：拍完立刻 `Ctrl+C` 停掉发布，否则 5.3 画不出圆

- [ ] **`21_draw_circle_run.png`**
  - 触发：`rosrun beginner_tutorials draw_circle.py`
  - 画面必须有：命令；启动日志含 `开始画圆: topic=/turtle1/cmd_vel, v=1.00 m/s, w=1.00 rad/s → 半径 ≈ 1.00 m`
  - 验真：确认 5.2 的 pub 已停， Publishers 只剩画圆节点

- [ ] **`22_turtle_circle_track.png`**
  - 触发：让画圆节点跑满一圈（约 6.28 s）后截图
  - 画面必须有：完整闭合圆，起点终点基本重合
  - 验真：不是直线、不是半圆、不是折线

## 附加题（选做，4 张）

- [ ] **`23_multi_turtle_launch.png`**
  - 触发：`roslaunch beginner_tutorials multi_turtle.launch`
  - 画面必须有：命令；**两个** turtlesim 窗口，背景色不同（偏红 / 偏蓝）
  - 验真：两个窗口都在，不是一个窗口截两次

- [ ] **`24_multi_turtle_pub.png`**
  - 触发：分别向 `/sim1/turtle1/cmd_vel` 和 `/sim2/turtle1/cmd_vel` 发 `-r 2` 指令
  - 画面必须有：两条完整命令；两只乌龟各自在动
  - 验真：只发 sim1 时 sim2 不动，反之亦然

- [ ] **`25_rqt_graph_multi.png`**
  - 触发：`rqt_graph`，选 `Nodes/Topics (all)`
  - 画面必须有：`rostopic_xxx → /sim1/turtle1/cmd_vel → /sim1/turtlesim` 与 sim2 那条**不相交**
  - 验真：能看清 `/sim1/` 与 `/sim2/` 前缀把两条链路完全隔开

- [ ] **`26_rqt_plot_cmd_vel.png`**
  - 触发：`rqt_plot /sim1/turtle1/cmd_vel/linear/x`
  - 画面必须有：曲线贴近 `1.0`；横轴为时间
  - 验真：采样毛刺属正常，不是报错

---

## 拍完自查（复制即用）

```bash
# 1. 数量应为 26
find imgs -maxdepth 1 -name '*.png' | wc -l

# 2. 每张图都被报告引用，且引用都能找到文件
python3 -c "import re,pathlib; r=pathlib.Path('.'); refs=set(re.findall(r'\\.\\./imgs/([0-9]{2}_[a-z0-9_]+\\.png)','\\n'.join(p.read_text() for p in r.rglob('*.md') if p.name!='全量文件内容.md'))); missing=[x for x in refs if not (r/'imgs'/x).exists()]; print('引用',len(refs),'缺失',len(missing),missing)"

# 3. 一键总检（拍图+替换占位符后应为 14 通过 / 0 失败）
bash tools/self_check.sh
```

> 拍图前第 2 条会显示 `引用 26 缺失 26`，这是**预期**；拍完并命名正确后应为 `引用 26 缺失 0 []`。
'''
write('截图拍摄执行清单.md', shoot_guide)

# ---------------------------------------------------------------- 8. 全量文件内容（最后生成，排除自身）
dump_lines = ['# 全量文件内容（逐文件全文，无省略）\n',
              '> 本文件按路径顺序逐个列出交付包内**除本文件自身**以外每个文件的完整内容。\n',
              '> 没有 `……略`、没有 `其他文件类似`。二进制 PNG 不在包内，故不列出。\n',
              '\n']
suffix_lang = {'.py': 'python', '.sh': 'bash', '.xml': 'xml', '.launch': 'xml',
               '.txt': 'text', '.md': 'markdown'}
for p in sorted(ROOT.rglob('*'), key=lambda x: str(x.relative_to(ROOT))):
    if not p.is_file() or p.name == '全量文件内容.md':
        continue
    rel = p.relative_to(ROOT).as_posix()
    lang = suffix_lang.get(p.suffix, '')
    content = p.read_text(encoding='utf-8').rstrip('\n')
    dump_lines.append(f'## 文件：`{rel}`\n\n')
    dump_lines.append('```' + lang + '\n' + content + '\n```\n\n')
write('全量文件内容.md', ''.join(dump_lines))

print('生成完成：', ROOT)
for p in sorted(ROOT.rglob('*')):
    if p.is_file():
        print(f'  {p.relative_to(ROOT)}  ({p.stat().st_size} bytes)')
