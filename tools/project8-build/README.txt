项目八生成脚本（初稿，2026-12-01）
底稿：客户框架 docs/requirements/8项目八 封装可复用的函数.docx（15 条批注）。
以项目一 v5 清洁版 docx 为版式模板：p3lib.py（与项目七初稿相同，含 switch/case/break/default/continue 的高亮）复制各类版式块，换上新内容。
content8.py：正文（改书稿就改这里）；图、表、例题按出现顺序自动编号（FIGS/TABS/EXS），正文用 fg()/tb()/ex() 引用，写出 fig/nums.json；
  课堂练习、课堂活动、趣味小站、AI 助学卡、实训巩固的数量写出 fig/stats.json，编写说明的“规模”由它给出。
  数据表格设为表头行跨页重复、行不拆分，8 行以内的短表整表不跨页；题干与后面的程序框同页（kn）。
figs8.py（载入 base4.py）：16 幅插图（HTML/SVG，shot.js 截成 4 倍图）；图中的电压、温度与程序的实测数据相同。
cons8.py：由实测输出 .wout 拼出运行结果截图：把 .in 中的各行依次插在输出中各个提示的后面，并加下划线。
  项目八的程序在两次输入之间也会输出含“：”的结果，所以提示按“请输入……：”“请选择……：”识别（DEFAULT），各程序的提示都这样写。
notes8.py《编写说明与参考答案》：答案中的运行结果、书中引用的编译器提示都从实测记录读取并断言核对，不符时报错，不会生成文档。
audit8.py《师生体验审计与优化说明》；res8.py 配套资源 zip（学生用/教师用分组、待补充练习、程序验证记录、插图原图、图片许可）。
wrun.sh：与项目七相同（键盘输入 .in 在运行时由 UTF-8 转为 GBK）。项目八没有死循环程序，wcap.sh 未使用（保留以便后续项目沿用）。
程序：code/project08/book（书中程序 38 个），code/project08/check（答案核对、参考答案、错误示范 36 个）。
  注意：程序名不要以 if_、for_ 等 cmd 内部命令开头——wrun.sh 生成的批处理会把它们当作命令解析出错。

重新生成（在 home-server 的生成环境容器中运行，见 tools/build-env/；仓库挂载为 /work）：
  1. 改了程序后重跑（check 目录同理）：
     tools/build-env/run.sh bash -c 'cd code/project08/book && CODE_DIR=$PWD bash /work/tools/project8-build/wrun.sh $(ls *.c | sed "s/\.c$//")'
     tools/build-env/run.sh bash -c 'cd code/project08/check && CODE_DIR=$PWD bash /work/tools/project8-build/wrun.sh $(ls *.c | sed "s/\.c$//")'
  2. 一键生成：tools/build-env/run.sh bash -c 'cd tools/project8-build && FIGS=1 bash build8.sh'
     输出在 build/：p8.docx 清洁版、p8.pdf 预览（LibreOffice 渲染）、notes8.docx、audit8.docx、res8.zip。
  3. 检查注释对齐：python3 tools/cmtchk.py build/p8.pdf （应输出 groups off by >2.5pt: 0）
依赖：python3（lxml、Pillow、python-docx、pypdf）、Node + Playwright、LibreOffice Writer、Noto Sans CJK 字体（生成环境容器中都已安装）。
