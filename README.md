# Week 1 作业说明

本目录包含 Ubuntu 20.04.6 LTS 的安装配置记录，以及一个 C++ Hello World 程序。

## 文件清单

| 文件 / 目录 | 说明 |
| --- | --- |
| `Ubuntu-20.04-安装配置记录.md` | 本机安装与配置完整记录，含 5 张截图证据（见文档第 14 节） |
| `hello.cpp` | C++ 源代码，功能为输出 `Hello, World!` |
| `hello` | 由 `hello.cpp` 编译生成的可执行文件（ELF 64-bit） |
| `build.sh` | 一键编译并运行，自动回退到本机 C++ 工具链 |
| `.gitignore` | Git 忽略规则（系统缓存、编辑器临时文件等） |
| `screenshots/` | 5 张证据图片：固件启动菜单、GRUB 脚本输出、VS Code 编译、桌面图标、系统版本验证 |
| `.vscode/launch.json` | VS Code 配置目录，当前为空配置，可忽略 |

## 编译与运行

最简单的方式（推荐）：

```bash
chmod +x build.sh
./build.sh
```

脚本优先使用系统 `g++`；若系统里没有，则自动使用本机 `~/.local/cxx-toolchain`。手动编译命令如下。

如果系统已安装 `g++`，直接执行：

```bash
g++ hello.cpp -o hello
./hello
```

本机 `g++` 未加入系统 PATH，实际使用的是已解包的本地工具链 `/home/xvlinyue/.local/cxx-toolchain`，复现命令如下：

```bash
TC=/home/xvlinyue/.local/cxx-toolchain
export PATH="$TC/usr/bin:$PATH"
export LIBRARY_PATH="$TC/usr/lib/x86_64-linux-gnu:$TC/lib/x86_64-linux-gnu"
export LD_LIBRARY_PATH="$TC/usr/lib/x86_64-linux-gnu:$TC/lib/x86_64-linux-gnu"
export C_INCLUDE_PATH="$TC/usr/include:$TC/usr/include/x86_64-linux-gnu"
export CPLUS_INCLUDE_PATH="$TC/usr/include/c++/9:$TC/usr/include/x86_64-linux-gnu/c++/9:$TC/usr/include/x86_64-linux-gnu:$TC/usr/include"
export GCC_EXEC_PREFIX="$TC/usr/lib/gcc/"

g++ hello.cpp -o hello
./hello
```

预期输出：

```text
Hello, World!
```

## 截图与文档

`screenshots/` 中的图片在 `Ubuntu-20.04-安装配置记录.md` 里以相对路径引用，因此整个文件夹需要一起保存或提交。每张图对应的章节、绝对路径和证明内容见文档第 14 节「截图证据索引」。
