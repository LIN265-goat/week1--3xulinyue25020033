#!/usr/bin/env bash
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
