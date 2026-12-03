#!/usr/bin/env bash
# 编译并运行 hello.cpp。
# 优先使用系统 g++；若系统中没有，则回退到本机已解包的 C++ 工具链。
set -euo pipefail

cd "$(dirname "$0")"

TC="$HOME/.local/cxx-toolchain"
if command -v g++ >/dev/null 2>&1; then
  CXX="$(command -v g++)"
elif [ -x "$TC/usr/bin/g++" ]; then
  export PATH="$TC/usr/bin:$PATH"
  export LIBRARY_PATH="$TC/usr/lib/x86_64-linux-gnu:$TC/lib/x86_64-linux-gnu"
  export LD_LIBRARY_PATH="$TC/usr/lib/x86_64-linux-gnu:$TC/lib/x86_64-linux-gnu"
  export C_INCLUDE_PATH="$TC/usr/include:$TC/usr/include/x86_64-linux-gnu"
  export CPLUS_INCLUDE_PATH="$TC/usr/include/c++/9:$TC/usr/include/x86_64-linux-gnu/c++/9:$TC/usr/include/x86_64-linux-gnu:$TC/usr/include"
  export GCC_EXEC_PREFIX="$TC/usr/lib/gcc/"
  CXX="$TC/usr/bin/g++"
else
  echo "错误：未找到 g++，请先安装 g++ 或准备 $TC 工具链。" >&2
  exit 1
fi

echo "使用编译器: $CXX"
"$CXX" -std=c++11 -Wall -o hello hello.cpp
echo "编译完成，运行 ./hello："
./hello
