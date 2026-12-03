# Ubuntu 20.04.6 LTS 安装与配置步骤（本机完整记录）

> 本文档不是通用教程，而是**把这台机器真实经历的安装与配置过程还原成可复现步骤**。
>
> **证据分级**：
>
> - 【实证】可直接从本机文件读出：`/var/log/installer/media-info`、`/etc/fstab`、`/var/log/apt/history.log`、`~/.bash_history`、现存脚本与 `.deb` 文件。
> - 【推断】由实证组合还原：例如安装器里选择了「其他选项 / Something else」，依据是最终 `/` 与 `/boot/efi` 落在手动指定的分区上且 Windows 分区完整保留。
> - 【标准流程】Ubuntu 20.04.6 桌面的通用图形步骤，用于把日志中没有记录点击顺序的部分补全。
> - 【截图】本机屏幕截图 / 实拍照片，用于直观复核命令输出与图形界面；共 5 张，集中在 `screenshots/` 目录，第 14 节给出完整路径索引。
>
> 整理时间：2026-12-03 10:55（GMT+8）。
>
> **图片路径说明**：文内图片均使用相对路径 `screenshots/文件名`，以本文档所在目录为基准；整个文件夹一起拷贝后图片仍可正常显示。

---

## 目录

1. [本机最终状态速览](#1-本机最终状态速览)
2. [硬件与固件背景](#2-硬件与固件背景)
3. [安装前准备](#3-安装前准备)
4. [系统安装：逐步图形操作](#4-系统安装逐步图形操作)
5. [安装后基础配置](#5-安装后基础配置)
6. [GRUB 启动菜单配置](#6-grub-启动菜单配置)
7. [Intel AX211 无线网卡专题](#7-intel-ax211-无线网卡专题)
8. [主线内核 6.12 试装与回退](#8-主线内核-612-试装与回退)
9. [常用软件安装](#9-常用软件安装)
10. [完整验证清单](#10-完整验证清单)
11. [证据文件与脚本索引](#11-证据文件与脚本索引)
12. [排错与重装注意事项](#12-排错与重装注意事项)
13. [重装检查清单](#13-重装检查清单)
14. [截图证据索引](#14-截图证据索引)

---

## 1. 本机最终状态速览

| 项目                 | 状态                                                                                             | 证据                                           |
| ------------------ | ---------------------------------------------------------------------------------------------- | -------------------------------------------- |
| 操作系统               | Ubuntu 20.04.6 LTS (Focal Fossa) amd64                                                         | 【实证】`/etc/os-release`                        |
| 安装介质               | `Ubuntu 20.04.6 LTS "Focal Fossa" - Release amd64 (20230316)`                                  | 【实证】`/var/log/installer/media-info`          |
| 安装日期               | 2026-12-02 05:00–05:12                                                                         | 【实证】安装器日志时间戳                                 |
| 启动方式               | UEFI + GRUB，`SecureBoot enabled`                                                               | 【实证】`/sys/firmware/efi`、`mokutil --sb-state` |
| 磁盘                 | 953.9 GB NVMe（`nvme0n1`）                                                                       | 【实证】`lsblk`                                  |
| Ubuntu `/`         | `/dev/nvme0n1p10`，ext4，约 100 GB                                                                | 【实证】`/etc/fstab`                             |
| Ubuntu `/boot/efi` | `/dev/nvme0n1p1`，vfat，200 MB                                                                   | 【实证】`/etc/fstab`                             |
| 交换空间               | `/swapfile`，2 GB（文件，不是分区）                                                                      | 【实证】`swapon --show`                          |
| 当前内核               | `5.15.0-139-generic`（HWE），保留 `5.15.0-67-generic`                                               | 【实证】`uname -r`、`dpkg -l`                     |
| 语言 / 时区            | `zh_CN.UTF-8` / `Asia/Shanghai (CST, +0800)`                                                   | 【实证】`locale`、`timedatectl`                   |
| 主机名 / 用户           | `xvlinyue-FLMH-XX` / `xvlinyue`                                                                | 【实证】`hostname` / 家目录                         |
| 软件源                | `cn.archive.ubuntu.com/ubuntu` focal 系列                                                        | 【实证】`/etc/apt/sources.list`                  |
| 网络                 | 有线已连接；无线 AX211 无 wlan 接口                                                                       | 【实证】`nmcli device status`                    |
| 关键软件               | `workbuddy 5.11.6`（apt 安装）；VS Code 1.149.0、GitHub Desktop 3.4.13、微信 4.1.13.29、Git 2.25.1（解包安装） | 【实证】`dpkg-deb -f`、`dpkg -l`                  |

---

## 2. 硬件与固件背景

了解这些背景，才能理解后面为什么要手动分区、为什么要升级 HWE 内核。

| 部件   | 识别结果                                                               |
| ---- | ------------------------------------------------------------------ |
| CPU  | `Intel(R) Core(TM) Ultra 5 125H`（混合架构，18 个逻辑 CPU）                  |
| 内存   | 30 GiB（约 32 GB）                                                    |
| 显卡   | `Intel Corporation Device 7d55 (rev 08)`（集成显卡）                     |
| 无线网卡 | `Intel Corporation Device 8086:7e40 (rev 20)`，即 AX211，驱动 `iwlwifi` |
| 磁盘   | `nvme0n1`，953.9 GB，GPT 分区表，UEFI 启动                                 |
| 安全启动 | `SecureBoot enabled`（会影响未签名内核与第三方驱动）                               |

磁盘分区现状（【实证】`lsblk`）：

```
nvme0n1                 953.9G  disk
├─nvme0n1p1               200M  part  vfat   /boot/efi     ← EFI 系统分区
├─nvme0n1p2                16M  part              （Windows 保留分区）
├─nvme0n1p3               300G  part  ntfs              （Windows C:）
├─nvme0n1p4                 1G  part  vfat              （Windows 恢复）
├─nvme0n1p5                20G  part  ntfs
├─nvme0n1p6                 1G  part  ntfs
├─nvme0n1p7               230G  part  ntfs
├─nvme0n1p8               200G  part  ntfs
├─nvme0n1p9               100G  part  ntfs
└─nvme0n1p10              100G  part  ext4   /           ← Ubuntu 根分区
```

`/etc/fstab` 中的关键行（【实证】）：

```text
# / was on /dev/nvme0n1p10 during installation
UUID=56673c64-b0cd-49b8-a794-7cc63e37bacd /   ext4  errors=remount-ro  0  1
# /boot/efi was on /dev/nvme0n1p1 during installation
UUID=8282-F5AE  /boot/efi  vfat  umask=0077  0  1
/swapfile       none       swap  sw          0  0
```

> 这两条注释是安装器写下的，直接证明安装时 `/` 与 `/boot/efi` 是手动指定的，且 Windows 分区全部保留。

---

## 3. 安装前准备

### 3.1 下载镜像

- 镜像：`ubuntu-20.04.6-desktop-amd64.iso`
- 来源：Ubuntu 官网或国内镜像站（清华、阿里、中科大等）。
- 校验（推荐，防止下载损坏）：

```bash
sha256sum ubuntu-20.04.6-desktop-amd64.iso
# 与官网 SHA256SUMS 中对应条目比对
```

### 3.2 制作启动 U 盘

- Windows：Rufus 或 balenaEtcher，分区类型选 **GPT**，目标系统类型选 **UEFI (非 CSMBIOS)**。
- Linux（谨慎操作）：

```bash
sudo dd if=ubuntu-20.04.6-desktop-amd64.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

> **危险**：`/dev/sdX` 必须替换为真实 U 盘。用 `lsblk` 确认容量和型号，写错会毁掉系统盘。

### 3.3 Windows 侧准备（双系统必做）

1. 备份 `C:` 及其他 NTFS 分区中的重要数据到移动硬盘/云盘。
2. 关闭 Windows「快速启动」：控制面板 → 电源选项 → 选择电源按钮的功能 → 取消勾选「启用快速启动」。
3. 如果启用了 BitLocker，先暂停 BitLocker（否则重启后可能要求恢复密钥）。
4. 在磁盘管理中压缩出一个未分配空间（本机最终用了约 100 GB 给 Ubuntu）。
5. 确认 Windows 的 EFI 分区存在（本机 `nvme0n1p1`，200 MB FAT32），安装 Ubuntu 时复用它，**不要格式化**。

### 3.4 固件（BIOS/UEFI）设置

1. 开机按 F2 / F12 / Del（视主板/机型）进入固件设置。
2. 启动模式选 **UEFI**，不要选 Legacy/CSM（本机安装日志显示安装了 `grub-efi-amd64-signed` 与 `shim-signed`，说明走的是 UEFI）。
3. 关闭 Secure Boot 可让第三方驱动/未签名内核更容易启动；本机目前保持 **Secure Boot 开启**，因此主线内核 6.12 试装后无法正常使用并最终卸载（见第 8 节）。
4. 将 U 盘设为第一启动项，或用一次性启动菜单直接选择 U 盘。

**图 3-1　固件「启动管理」菜单（实拍）**

![固件启动管理菜单中同时列出 HDD Device 1 与 Windows Boot Manager](<screenshots/bd7c7b3c3c6b0fe4e26fcd2614700e02.jpg>)

这是开机时按启动热键进入的**固件层**启动管理界面（中文菜单），列表中有两个条目：`HDD Device 1`（当前高亮）与 `Windows Boot Manager`。可以读出三点：

- Windows 的 UEFI 启动项仍然存在，说明安装 Ubuntu 时没有覆盖或格式化 EFI 分区（与 3.3 节第 5 点、4.3 节第 2 点一致）。
- 选择 `HDD Device 1` 进入磁盘上的 GRUB，再由 GRUB 选择 Ubuntu 或 Windows；第 6 节 `update-grub` 的输出也证实 Windows Boot Manager 被扫描进了 GRUB 菜单。
- 这是固件启动菜单，**不是** Ubuntu 的 GRUB 菜单。排错时要先分清系统卡在哪一层： 固件层看不到 Windows 条目 → 查 EFI 分区/固件设置；GRUB 层看不到 → 查 `os-prober` 与 `update-grub`。

---

## 4. 系统安装：逐步图形操作

【标准流程】+【推断】，分区结果由 `/etc/fstab` 证实。

### 4.1 启动安装器

1. 从 U 盘启动，出现 GRUB 菜单后选择 **Install Ubuntu**（或中文「安装 Ubuntu」）。
2. 欢迎界面语言选择 **中文（简体）**，点击「继续」。
3. 键盘布局选择 **Chinese** 或保留默认 English（美式键盘），点击「继续」。

### 4.2 准备安装

1. 「连接到互联网」：可跳过；本机安装完成后使用国内源更新。
2. 「更新和其他软件」：
   - 选择 **正常安装**（包含办公软件、浏览器、媒体工具）。
   - 勾选 **安装第三方软件**（无线网卡固件、显卡相关组件等需要）。
   - 当前系统语言为 `zh_CN.UTF-8`，并装有 `fonts-noto-cjk`、`fonts-arphic-uming` 等中文字体，说明中文支持已安装。

### 4.3 关键：选择「其他选项」手动分区

> 【推断】安装类型选了 **Something else / 其他选项**，而不是「与 Windows 共存」。理由：安装器自动共存通常会把 Ubuntu 放在一个分区里并可能调整 EFI；而本机 `/` 落在 `p10`、EFI 复用 `p1`、其余 NTFS 完全未动，是典型的手动指定结果。

在「安装类型」界面：

1. 选择 **其他选项（Something else）**，点击「继续」。
2. 在分区表中找到 `/dev/nvme0n1p1`（200 MB，FAT32）：
   - 选中 → 点「更改（Change）」→ 用途选 **EFI 系统分区**；
   - **勾选「不要格式化这个分区」**，挂载点填 `/boot/efi`。
3. 找到未分配空间（约 100 GB）：
   - 点「+」新建分区；
   - 大小：全部剩余（约 100 GB，可填 `102400` MB）；
   - 类型：**主分区**；
   - 用途：**Ext4 日志文件系统**；
   - 挂载点：`/`；
   - 确认创建。
4. **不需要**单独创建 swap 分区：Ubuntu 20.04 安装器默认创建 `/swapfile`，本机为 2 GB（【实证】`swapon --show`）。
5. 逐项核对，确保以下 NTFS 分区的「格式化」列为空：`p3`、`p5`、`p6`、`p7`、`p8`、`p9`。
6. 「安装启动引导器的设备」选择 **`/dev/nvme0n1`**（整块磁盘），UEFI 会把引导文件写入 `p1` 的 `EFI/ubuntu/` 目录。

分区目标汇总：

| 设备                  | 大小                    | 文件系统    | 挂载点         | 格式化 | 说明                  |
| ------------------- | --------------------- | ------- | ----------- | --- | ------------------- |
| `nvme0n1p1`         | 200 MB                | FAT32   | `/boot/efi` | 否   | 复用 Windows 的 EFI 分区 |
| `nvme0n1p10`        | 100 GB                | ext4    | `/`         | 是   | Ubuntu 根目录          |
| `nvme0n1p2`         | 16 MB                 | —       | —           | 否   | Windows 保留分区        |
| `nvme0n1p3`         | 300 GB                | NTFS    | —           | 否   | Windows C 盘         |
| `nvme0n1p4`         | 1 GB                  | FAT32   | —           | 否   | Windows 恢复分区        |
| `nvme0n1p5/6/7/8/9` | 20G/1G/230G/200G/100G | NTFS    | —           | 否   | Windows 数据分区        |
| 交换空间                | 2 GB                  | swap 文件 | `/swapfile` | —   | 安装器自动创建             |

### 4.4 用户与时区设置

1. 时区：在地图上选 **Shanghai**，或手动选 `Asia/Shanghai`（本机当前时区证实为 `CST, +0800`）。
2. 填写用户信息（本机）：
   - 姓名：`xvlinyue`
   - 用户名：`xvlinyue`
   - 计算机名：`xvlinyue-FLMH-XX`
   - 设置登录密码。
3. 点击「现在安装」，确认分区更改对话框（只有 `p10` 会被格式化）。

### 4.5 安装过程与首次重启

1. 安装器复制文件、安装基础系统、配置 grub（约几分钟到十几分钟）。
2. 出现「安装完成，请重新启动计算机」时重启，并拔出 U 盘。
3. 开机进入 GRUB：选择 **Ubuntu** 进入新系统；也可选择 Windows Boot Manager 进入原系统。
4. 首次登录后的引导设置：语言中文、键盘中文、隐私选项、是否联网检查更新、是否登录在线账号——按需选择即可。

---

## 5. 安装后基础配置

### 5.1 更新软件源与系统

本机使用国内源（【实证】`/etc/apt/sources.list`）：

```text
deb http://cn.archive.ubuntu.com/ubuntu/ focal main restricted
deb http://cn.archive.ubuntu.com/ubuntu/ focal-updates main restricted
deb http://cn.archive.ubuntu.com/ubuntu/ focal universe
deb http://cn.archive.ubuntu.com/ubuntu/ focal-updates universe
deb http://cn.archive.ubuntu.com/ubuntu/ focal multiverse
deb http://cn.archive.ubuntu.com/ubuntu/ focal-updates multiverse
deb http://cn.archive.ubuntu.com/ubuntu/ focal-backports main restricted universe multiverse
deb http://security.ubuntu.com/ubuntu focal-security main restricted
deb http://security.ubuntu.com/ubuntu focal-security universe
deb http://security.ubuntu.com/ubuntu focal-security multiverse
```

执行更新：

```bash
sudo apt update          # 刷新软件包索引
sudo apt upgrade -y      # 升级已安装包
```

【实证】apt 历史显示 2026-12-02 19:11–19:17 执行过 `apt install linux-generic-hwe-20.04` 和 `apt upgrade -y`。

### 5.2 升级 HWE 内核栈

Ubuntu 20.04 初始内核较旧，对新硬件（尤其是 AX211 Wi-Fi 6E）支持不佳，因此需要 HWE（Hardware Enablement）内核：

```bash
sudo apt install -y --install-recommends linux-generic-hwe-20.04
sudo apt upgrade -y
```

结果：内核从 `5.15.0-67-generic` 升级到 `5.15.0-139-generic`（【实证】`dpkg -l 'linux-image-*'`）。

### 5.3 确认语言与时区（本机已配置）

```bash
locale                  # LANG=zh_CN.UTF-8
timedatectl             # Time zone: Asia/Shanghai (CST, +0800)
```

如需修改：

```bash
sudo timedatectl set-timezone Asia/Shanghai
sudo apt install language-pack-zh-hans fonts-noto-cjk
```

---

## 6. GRUB 启动菜单配置

### 6.1 背景

Ubuntu 20.04 默认 `GRUB_TIMEOUT_STYLE=hidden`，开机不显示菜单，双系统用户难以选择 Windows。本机已把它改为显示菜单。

### 6.2 本机使用的方法

脚本：`/home/xvlinyue/WorkBuddy/2026-12-03-10-19-57/enable_grub_menu.sh`

```bash
#!/usr/bin/env bash
set -euo pipefail

CONF="/etc/default/grub"
BACKUP="${CONF}.bak.$(date +%F)"

cp "$CONF" "$BACKUP"

if grep -q '^GRUB_TIMEOUT_STYLE=' "$CONF"; then
  sed -i 's/^GRUB_TIMEOUT_STYLE=.*/GRUB_TIMEOUT_STYLE=menu/' "$CONF"
else
  echo 'GRUB_TIMEOUT_STYLE=menu' >> "$CONF"
fi

update-grub

echo "GRUB 菜单已启用，等待 10 秒。"
echo "原配置已备份到：$BACKUP"
```

等效手动命令：

```bash
sudo cp /etc/default/grub /etc/default/grub.bak.$(date +%F)
sudo sed -i 's/^GRUB_TIMEOUT_STYLE=.*/GRUB_TIMEOUT_STYLE=menu/' /etc/default/grub
sudo update-grub
```

### 6.3 当前配置与备份

【实证】`/etc/default/grub` 中：

```text
GRUB_DEFAULT=0
GRUB_TIMEOUT_STYLE=menu
GRUB_TIMEOUT=10
```

相关备份文件：

```text
/etc/default/grub.bak.2026-12-03   ← 脚本执行前备份
/etc/default/grub.save
/etc/default/grub.save.1
/etc/default/grub.ucf-dist          ← apt 升级时自动生成
```

> 若改坏了 GRUB 配置，从备份恢复后再次执行 `sudo update-grub` 即可。

**图 6-1　执行 enable_grub_menu.sh 的终端输出（10:36 截图）**

![执行 GRUB 菜单启用脚本后 update-grub 扫描到两个内核和 Windows Boot Manager](<screenshots/2026-12-03 10-36-03 的屏幕截图.png>)

截图中的命令与关键输出为：

```text
$ sudo bash /home/xvlinyue/WorkBuddy/2026-12-03-10-19-57/enable_grub_menu.sh
Sourcing file `/etc/default/grub'
Sourcing file `/etc/default/grub.d/init-select.cfg'
正在生成 grub 配置文件 ...
找到 Linux 镜像：/boot/vmlinuz-5.15.0-139-generic
找到 initrd 镜像：/boot/initrd.img-5.15.0-139-generic
找到 Linux 镜像：/boot/vmlinuz-5.15.0-67-generic
找到 initrd 镜像：/boot/initrd.img-5.15.0-67-generic
找到 Windows Boot Manager 位于 /dev/nvme0n1p1@/EFI/Microsoft/Boot/bootmgfw.efi
Adding boot menu entry for UEFI Firmware Settings
完成
GRUB 菜单已启用，等待 10 秒。
原配置已备份到：/etc/default/grub.bak.2026-12-03
```

这张图把 6.2 节的脚本和 6.3 节的配置结果串了起来：脚本确实执行成功，备份文件 `grub.bak.2026-12-03` 现场生成；`GRUB_TIMEOUT=10` 在提示语中体现为「等待 10 秒」；同时确认两个内核（139 与 67）和 Windows 都在启动菜单中——这是第 1 节「保留旧内核」和 3.4 节图 3-1「双启动仍在」的直接证据。注意 `Adding boot menu entry for UEFI Firmware Settings` 是正常输出，表示固件设置项也被加入了 GRUB 菜单。

---

## 7. Intel AX211 无线网卡专题

### 7.1 问题识别

【实证】硬件与驱动：

```bash
lspci -nnk | grep -A3 -i 'network controller'
# 00:14.3 Network controller [0280]: Intel Corporation Device [8086:7e40] (rev 20)
#         Kernel modules: iwlwifi
```

这是 Intel Wi-Fi 6E AX211（Meteor Lake CNVi 平台，B0 stepping）。

### 7.2 根因分析

`~/WorkBuddy/2026-12-02-18-17-36/wifi-fix/fix-wifi.sh` 的注释写得很清楚：

1. 初始内核 `5.15.0-67` 的 `iwlwifi` 驱动只请求 `iwlwifi-ma-a0-hr-b0-66.ucode`；
2. Ubuntu 官方 `linux-firmware` 包从未包含 `ma-a0` 系列固件；
3. 该网卡实际需要 `ma-b0-hr-b0-86` 固件，由更新的 iwlwifi backport 驱动支持；
4. 解决思路：升级 HWE 内核栈（带新驱动）+ 补充 `ma-b0` 固件。

本机准备的固件目录 `~/WorkBuddy/2026-12-02-18-17-36/wifi-fix/firmware/` 包含：

```text
iwlwifi-ma-b0-gf4-a0-83.ucode / -86 / -89 / .pnvm
iwlwifi-ma-b0-gf-a0-83.ucode  / -86 / -89 / .pnvm
iwlwifi-ma-b0-hr-b0-83.ucode  / -86 / -89
```

### 7.3 已执行的修复步骤

脚本 `fix-wifi.sh` 的内容（已按本机实际文件整理）：

```bash
#!/bin/bash
set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "=== [1/5] 更新软件源 ==="
sudo apt update

echo "=== [2/5] 升级 HWE 内核与 iwlwifi 驱动到最新版 ==="
sudo apt install -y --install-recommends linux-generic-hwe-20.04
sudo apt upgrade -y

echo "=== [3/5] 确保无线固件为最新并补充 ma-b0 固件 ==="
sudo apt install -y linux-firmware
if [ -d "$SCRIPT_DIR/firmware" ]; then
    sudo cp -v "$SCRIPT_DIR"/firmware/iwlwifi-ma-b0-*.ucode /lib/firmware/
    sudo cp -v "$SCRIPT_DIR"/firmware/iwlwifi-ma-b0-*.pnvm /lib/firmware/ 2>/dev/null || true
fi

echo "=== [4/5] 为新内核更新 initramfs ==="
NEW_KVER=$(ls -1 /lib/modules | grep -E '^5\.15\.' | sort -V | tail -1)
echo "检测到新内核版本: $NEW_KVER"
sudo update-initramfs -u -k "$NEW_KVER"

echo "=== [5/5] 更新 GRUB 引导配置 ==="
sudo update-grub

echo "修复完成，请重启：sudo reboot"
```


### 7.4 验证命令

```bash
ip link show                  # 期望出现 wlan0 / wlp*s0
nmcli device status           # 期望 TYPE 为 wifi 的设备
dmesg -T | grep -i iwlwifi    # 期望看到 firmware 加载成功
ls /lib/firmware/iwlwifi-ma-b0-*.ucode
```

### 7.5 2026-12-03 复查结论：问题仍未解决

【实证】当前状态：

- `nmcli device status` 只显示 `enxa6f6e8ca07ad`（有线）和 `lo`，**没有 wifi 设备**；
- `dmesg -T` 显示（2026-12-03 10:39:34 本次启动）：

```text
iwlwifi 0000:00:14.3: Direct firmware load for iwlwifi-ma-a0-hr-b0-66.ucode failed with error -2
...（39~66 全部失败）...
iwlwifi 0000:00:14.3: no suitable firmware found!
iwlwifi 0000:00:14.3: minimum version required: iwlwifi-ma-a0-hr-b0-39
iwlwifi 0000:00:14.3: maximum version supported: iwlwifi-ma-a0-hr-b0-66
```

说明：当前 `5.15.0-139` 的 `iwlwifi` 仍在请求 `ma-a0` 固件，复制进去的 `ma-b0` 固件根本没被请求到。脚本里的判断（升级 HWE 后驱动会支持 ma-b0）对这块 rev20 网卡并不成立。

**后续可选方案**（需自行验证）：

1. 安装带新版 `iwlwifi` backport 的内核（如主线 6.x），但 Secure Boot 开启时需注册 MOK；本机试过 6.12 后回退，见第 8 节。
2. 从 `linux-firmware` 上游获取 `iwlwifi-ma-a0-hr-b0-*.ucode` 并放入 `/lib/firmware/`，再 `sudo update-initramfs -u`。
3. 临时方案：使用有线网络或 USB 无线网卡。

---

## 8. 主线内核 6.12 试装与回退

【实证】`~/.bash_history` 中的命令：

```bash
/home/xvlinyue/WorkBuddy/2026-12-02-19-26-23/ubuntu-mainline-kernel.sh -i 6.12
sudo /home/xvlinyue/WorkBuddy/2026-12-02-19-26-23/ubuntu-mainline-kernel.sh -i 6.12
sudo ./ubuntu-mainline-kernel.sh -r 6.12
```

脚本来源：`pimlie/ubuntu-mainline-kernel.sh`，作用是从 `kernel.ubuntu.com/~kernel-ppa/mainline/` 下载并安装主线内核 `.deb`。

### 8.1 安装命令

```bash
cd /home/xvlinyue/WorkBuddy/2026-12-02-19-26-23
sudo bash ubuntu-mainline-kernel.sh -i 6.12
```

脚本会：下载索引 → 校验 GPG 签名与 SHA256 → 下载 `linux-image`/`headers`/`modules` 的 `.deb` → `dpkg -i` 安装 → 生成 GRUB 条目。

相关选项：

| 选项 | 含义 |
| --- | --- |
| `-i VERSION` | 安装指定版本；不写版本则装最新 |
| `-r VERSION` | 卸载指定版本 |
| `-l` / `-r`（列表模式） | 查看本地/远程可用版本 |
| `-do` | 只下载不安装 |
| `--yes` | 所有询问自动确认 |

### 8.2 卸载回退

```bash
sudo bash ubuntu-mainline-kernel.sh -r 6.12
```

### 8.3 当前结果

【实证】`dpkg -l 'linux-image-*'` 只列出：

```text
linux-image-5.15.0-139-generic   5.15.0-139.149~20.04.1
linux-image-5.15.0-67-generic    5.15.0-67.74~20.04.1
linux-image-generic-hwe-20.04    5.15.0.139.149~20.04.1
```

即 6.12 已被卸载，系统运行在 HWE 内核上。

> **重要提醒**：本机 `SecureBoot enabled`。Ubuntu 主线内核默认未签名，启用 Secure Boot 时可能直接无法启动，或需要按提示注册 MOK（Machine Owner Key）。这也是保留旧内核、谨慎试装主线内核的原因。

---

## 9. 常用软件安装

### 9.1 WorkBuddy（apt 正式安装）

安装包：`/home/xvlinyue/下载/WorkBuddy-linux-x64-deb-5.11.6.44396970-0f347fd9.deb`

【实证】apt 历史：`2026-12-02 16:37:17` 执行

```bash
cd ~/下载
sudo apt install ./WorkBuddy-linux-x64-deb-5.11.6.44396970-0f347fd9.deb
```

当前状态：`dpkg -l workbuddy` → `install ok installed 5.11.6`。

### 9.2 VS Code / Git / GitHub Desktop / 微信（解包安装）

安装包目录：`/home/xvlinyue/WorkBuddy/2026-12-02-19-26-23/`

| `.deb` 文件 | 包名 | 版本 | 架构 |
| --- | --- | --- | --- |
| `vscode-stable-amd64.deb` | code | 1.149.0-1796167719 | amd64 |
| `git_1%3a2.25.1-1ubuntu3.14_amd64.deb` | git | 1:2.25.1-1ubuntu3.14 | amd64 |
| `git-man_1%3a2.25.1-1ubuntu3.14_all.deb` | git-man | 1:2.25.1-1ubuntu3.14 | all |
| `GitHubDesktop-linux-amd64-3.4.13.deb` | github-desktop | 3.4.13-linux1 | amd64 |
| `WeChatLinux_x86_64.deb` | wechat | 4.1.13.29 | amd64 |

【实证】这些包**没有**通过 apt/dpkg 注册（`dpkg -s code github-desktop wechat` 显示未安装），而是解包到 `~/Applications/`，再用 `~/.local/bin/` 下的启动脚本调用。

#### 通用解包流程

```bash
mkdir -p ~/Applications/vscode ~/.local/bin
dpkg-deb -x /path/to/vscode-stable-amd64.deb ~/Applications/vscode
```

#### 本机四个启动脚本（原文）

`~/.local/bin/code`：

```bash
#!/bin/sh
exec /home/xvlinyue/Applications/vscode/usr/share/code/code "$@"
```

`~/.local/bin/git`：

```bash
#!/bin/sh
export GIT_EXEC_PATH=/home/xvlinyue/Applications/git/usr/lib/git-core
exec /home/xvlinyue/Applications/git/usr/bin/git "$@"
```

`~/.local/bin/github-desktop`：

```bash
#!/bin/sh
exec /home/xvlinyue/Applications/github-desktop/usr/lib/github-desktop/github-desktop "$@"
```

`~/.local/bin/wechat`：

```bash
#!/bin/bash
unset ELECTRON_RUN_AS_NODE
cd /home/xvlinyue/Applications/wechat/opt/wechat || exit 1
exec /home/xvlinyue/Applications/wechat/opt/wechat/wechat "$@"
```

创建后赋予执行权限：

```bash
chmod +x ~/.local/bin/code ~/.local/bin/git ~/.local/bin/github-desktop ~/.local/bin/wechat
```

#### PATH 配置

`~/.profile` 第 25–26 行已加入：

```bash
if [ -d "$HOME/.local/bin" ] ; then
    PATH="$HOME/.local/bin:$PATH"
fi
```

注销重登或 `source ~/.profile` 后即可直接输入 `code`、`git` 等命令。

#### 桌面快捷方式

`~/桌面/` 下已有三个 `.desktop` 文件（【实证】`Exec` 字段）：

| 文件 | Exec |
| --- | --- |
| `Visual Studio Code.desktop` | `/home/xvlinyue/.local/bin/code %F` |
| `GitHub Desktop.desktop` | `/home/xvlinyue/.local/bin/github-desktop %U` |
| `微信.desktop` | `/home/xvlinyue/.local/bin/wechat %U` |

如需恢复，可新建 `.desktop` 文件并执行：

```bash
chmod +x ~/桌面/*.desktop
```

> 注意：`~/Desktop/` 目录另有一个 GitHub Desktop 快捷方式，两者并不相同；GNOME 桌面显示的是 `~/桌面/`。

**图 9-1　VS Code 中编译运行 C++ 程序（11:14 截图）**

![VS Code 内置终端运行 run_cpp.sh 编译 hello.cpp 并输出 Hello World](<screenshots/2026-12-03 11-14-56 的屏幕截图.png>)

终端逐字内容：

```text
xvlinyue@xvlinyue-FLMH-XX:~/桌面/week1 xulinyue25020033$ cd /home/xvlinyue/WorkBuddy/2026-12-03-10-43-06
xvlinyue@xvlinyue-FLMH-XX:~/WorkBuddy/2026-12-03-10-43-06$ ./run_cpp.sh hello.cpp
=> 编译 hello.cpp
=> 运行 hello
----------------------------------------
Hello, World!
----------------------------------------
```

这说明：VS Code 不仅已安装，而且能调用系统编译器完成 C++ 的编译与运行；`~/.local/bin` 中的命令与当前用户环境正常。左侧扩展栏还能看到大量 Python 相关扩展，右侧是 Copilot 聊天面板，说明开发环境已可实际使用——这比 `dpkg` 查询结果更能证明「解包安装」是成功的。

**图 9-2　安装完成后的 Ubuntu 桌面（10:14 截图）**

![Ubuntu 桌面，左侧停靠栏与桌面上的 GitHub Desktop、Visual Studio Code、微信图标](<screenshots/2026-12-03 10-14-01 的屏幕截图.png>)

桌面上可见 `GitHub Desktop`、`Visual Studio Code`、`微信 (WeChat)` 三个图标，以及本次作业目录 `week1 xulinyue2502...`；左侧停靠栏另有 Firefox、Thunderbird、文件管理器、系统设置、Ubuntu 软件中心等。这与 9.2 节表格中 `~/桌面/*.desktop` 的三条记录一一对应，说明快捷方式已生成并被 GNOME 识别。画面是完整的 GNOME 桌面会话（木桥风景壁纸），可据此确认系统已正常进入图形界面，而不是恢复模式或纯命令行环境。

---

## 10. 完整验证清单

按顺序执行，括号中是本机的实际结果。

### 10.1 系统与内核

```bash
lsb_release -a                      # Ubuntu 20.04.6 LTS
uname -a                            # Linux ... 5.15.0-139-generic ... x86_64
dpkg -l 'linux-image-*' | grep ^ii  # 5.15.0-139 与 5.15.0-67
lscpu | head -20                    # Core Ultra 5 125H, 18 CPU
free -h                             # 30Gi 内存
```

**图 10-1　lsb_release -a 与用户目录实测（10:09 截图）**

![终端中 lsb_release -a 显示 Ubuntu 20.04.6 LTS focal](<screenshots/2026-12-03 10-09-02 的屏幕截图.png>)

截图中的关键输出：

```text
xvlinyue@xvlinyue-FLMH-XX:~$ lsb_release -a
No LSB modules are available.
Distributor ID: Ubuntu
Description:    Ubuntu 20.04.6 LTS
Release:        20.04
Codename:       focal
```

主机名 `xvlinyue-FLMH-XX`、发行版描述与第 1 节表格一致；同一屏的 `ls` 输出显示家目录含 `Applications`、`Desktop`、`Downloads`、`桌面`、`下载`、`WorkBuddy` 等，与第 9 节解包软件的安装路径相互印证。截图中还有一条 `sudo: downloads：找不到命令`，那只是首字母误敲成 `sudo downloads`，并非系统故障。

### 10.2 分区与挂载

```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT
cat /etc/fstab
mount | grep -E ' / | /boot/efi '
swapon --show                       # /swapfile 2G
df -h / /boot/efi
```

期望：`/` 来自 `nvme0n1p10`（ext4），`/boot/efi` 来自 `nvme0n1p1`（vfat）。

### 10.3 固件与引导

```bash
[ -d /sys/firmware/efi ] && echo UEFI || echo Legacy
mokutil --sb-state                  # SecureBoot enabled
grep -E 'GRUB_(DEFAULT|TIMEOUT|TIMEOUT_STYLE)' /etc/default/grub
sudo efibootmgr -v | head -20       # 查看 Ubuntu / Windows Boot Manager 条目
```

### 10.4 网络（无线问题复核）

```bash
nmcli device status                 # 期望 wifi 设备；目前只有有线
ip -br link
lspci -nnk | grep -A3 -i 'network controller'
dmesg -T | grep -i iwlwifi | tail -20
rfkill list
```

### 10.5 语言、时区与软件

```bash
locale | head -5                    # zh_CN.UTF-8
timedatectl | grep 'Time zone'      # Asia/Shanghai
dpkg -l workbuddy                   # 5.11.6
code --version                      # 1.149.0（需 ~/.local/bin 在 PATH）
git --version                       # 2.25.1
ls ~/桌面/*.desktop
```

---

## 11. 证据文件与脚本索引

| 路径 | 作用 |
| --- | --- |
| `/var/log/installer/media-info` | 安装介质完整名称与日期 |
| `/var/log/installer/debug` | 安装器调试日志 |
| `/var/log/installer/syslog` | 安装过程系统日志 |
| `/var/log/installer/partman` | 分区器操作日志 |
| `/var/log/installer/initial-status.gz` | 安装完成瞬间的软件包清单 |
| `/var/log/installer/casper.log` | live 系统启动日志 |
| `/etc/fstab` | `/` 与 `/boot/efi` 的 UUID、注释中的安装记录 |
| `/etc/default/grub` 及 `.bak.2026-12-03` | GRUB 配置与修改前备份 |
| `/etc/apt/sources.list` | 使用的软件源 |
| `/var/log/apt/history.log` | WorkBuddy、HWE 内核、GRUB 包的安装记录 |
| `~/.bash_history` | 无线修复、内核试装/回退、软件安装命令 |
| `~/.profile` | `~/.local/bin` 加入 PATH 的配置 |
| `~/.local/bin/` | code / git / github-desktop / wechat 启动脚本 |
| `~/桌面/*.desktop` | 图形桌面入口 |
| `~/下载/WorkBuddy-*.deb` | WorkBuddy 安装包 |
| `~/WorkBuddy/2026-12-02-18-17-36/wifi-fix/fix-wifi.sh` | 无线修复脚本 |
| `~/WorkBuddy/2026-12-02-18-17-36/wifi-fix/firmware/` | AX211 的 ma-b0 固件 |
| `~/WorkBuddy/2026-12-02-19-26-23/ubuntu-mainline-kernel.sh` | 主线内核安装/卸载脚本 |
| `~/WorkBuddy/2026-12-02-19-26-23/*.deb` | VS Code、Git、GitHub Desktop、微信安装包 |
| `~/WorkBuddy/2026-12-03-10-19-57/enable_grub_menu.sh` | GRUB 菜单启用脚本 |
| `~/桌面/week1 xulinyue25020033/screenshots/` | 5 张图形/命令输出截图，见第 14 节 |

---

## 12. 排错与重装注意事项

1. **Windows 数据**：重装时 `p3`、`p5`~`p9` 等 NTFS 分区绝对不能格式化；在分区界面逐项核对「格式化」列。
2. **EFI 分区**：已存在时只指定挂载点 `/boot/efi`，不要勾选格式化，否则会破坏 Windows 引导项。
3. **Secure Boot**：当前为开启状态。安装未签名的主线内核或第三方内核模块前，需准备 MOK 注册；否则系统可能黑屏或无法进入。
4. **分区设备名**：重装环境中 U 盘可能占用 `sda`，NVMe 仍是 `nvme0n1`。一切以 `lsblk` 实际输出为准，不要盲抄设备名。
5. **无线网卡**：目前无 wlan 接口，安装过程如果需要联网，优先使用有线网络。
6. **解包软件**：重装系统后 `~/Applications` 和 `~/.local/bin` 会丢失，需重新解包 `.deb` 并恢复启动脚本与 PATH。
7. **GRUB 丢失 Windows 条目**：执行 `sudo os-prober`（如未启用）后 `sudo update-grub`；或在固件启动菜单直接选 Windows Boot Manager。
8. **apt 锁冲突**：若更新时报 `Could not get lock`，先确认没有其他软件管理器在运行，不要直接删除锁文件。

---

## 13. 重装检查清单

按顺序打勾：

- [ ] 下载 ISO 并校验 SHA256
- [ ] 制作 UEFI 启动 U 盘（GPT）
- [ ] 备份 Windows 数据、关闭快速启动、暂停 BitLocker
- [ ] 固件中设置 UEFI 启动，必要时关闭 Secure Boot
- [ ] 安装器选择「其他选项」手动分区
- [ ] `p1` → `/boot/efi`，不格式化
- [ ] 新建约 100 GB ext4 → `/`，格式化
- [ ] NTFS 分区保持原样，不格式化
- [ ] 引导器安装到 `/dev/nvme0n1`
- [ ] 用户 `xvlinyue`、时区 `Asia/Shanghai`、语言 `zh_CN.UTF-8`
- [ ] 重启后 GRUB 中 Ubuntu 与 Windows 都能进入
- [ ] `sudo apt update && sudo apt upgrade -y`
- [ ] `sudo apt install -y --install-recommends linux-generic-hwe-20.04`
- [ ] 运行 `enable_grub_menu.sh` 显示 GRUB 菜单
- [ ] 安装 WorkBuddy：`sudo apt install ./WorkBuddy-*.deb`
- [ ] 解包 VS Code / Git / GitHub Desktop / 微信，恢复启动脚本与 `.desktop`
- [ ] 按第 10 节执行完整验证
- [ ] 无线网卡问题按第 7 节方案处理（当前未解决）

---

## 14. 截图证据索引

文内共插入 5 张图片：4 张为 2880×1920 的 PNG 屏幕截图，1 张为 1707×1280 的 JPG 实拍照片。相对路径以本文档所在目录为基准；绝对路径用于直接定位原文件。

| 图号 | 相对路径（文内引用） | 绝对路径 | 插入位置 | 这张图说明了什么 |
| --- | --- | --- | --- | --- |
| 图 3-1 | `screenshots/bd7c7b3c3c6b0fe4e26fcd2614700e02.jpg` | `/home/xvlinyue/桌面/week1 xulinyue25020033/screenshots/bd7c7b3c3c6b0fe4e26fcd2614700e02.jpg` | 3.4 固件设置 | 固件启动管理菜单同时有 `HDD Device 1` 与 `Windows Boot Manager`，双启动条目保留 |
| 图 6-1 | `screenshots/2026-12-03 10-36-03 的屏幕截图.png` | `/home/xvlinyue/桌面/week1 xulinyue25020033/screenshots/2026-12-03 10-36-03 的屏幕截图.png` | 6.3 GRUB 配置与备份 | 执行 `enable_grub_menu.sh` 成功，扫描到 5.15.0-139/67 两个内核和 Windows Boot Manager，备份文件现场生成 |
| 图 9-1 | `screenshots/2026-12-03 11-14-56 的屏幕截图.png` | `/home/xvlinyue/桌面/week1 xulinyue25020033/screenshots/2026-12-03 11-14-56 的屏幕截图.png` | 9.2 解包安装软件 | VS Code 可调编译器运行 `hello.cpp`，输出 `Hello, World!`；开发环境可用 |
| 图 9-2 | `screenshots/2026-12-03 10-14-01 的屏幕截图.png` | `/home/xvlinyue/桌面/week1 xulinyue25020033/screenshots/2026-12-03 10-14-01 的屏幕截图.png` | 9.2 解包安装软件 | 桌面与停靠栏可见 GitHub Desktop、VS Code、微信等图标，验证 `.desktop` 快捷方式生效 |
| 图 10-1 | `screenshots/2026-12-03 10-09-02 的屏幕截图.png` | `/home/xvlinyue/桌面/week1 xulinyue25020033/screenshots/2026-12-03 10-09-02 的屏幕截图.png` | 10.1 系统与内核 | `lsb_release -a` 输出 Ubuntu 20.04.6 LTS / focal，主机名 `xvlinyue-FLMH-XX` |

**使用提示**：若把 Markdown 单独拷走而没带 `screenshots/` 文件夹，图片会显示为断链，此时按上表绝对路径换成本机实际位置即可。若后续新增截图，可继续放在同一目录，并在对应章节按 `![图注](<screenshots/文件名>)` 的格式引用（文件名含空格时必须保留尖括号）。

---

**文档结束。** 本文所有结论均可由第 11 节列出的本机文件及第 14 节列出的截图复核；若重装后硬件或分区发生变化，请以实测输出为准。
