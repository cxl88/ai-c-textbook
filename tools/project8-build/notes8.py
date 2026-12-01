# 生成《项目八-编写说明与参考答案》。用法：python3 notes8.py 输出.docx fig/nums.json 书中程序目录 核对程序目录
# 参考答案中的运行结果、书中引用的编译器提示都从实测记录（.wout、.wdiag）中读取并断言核对（chk/ok），
# 答案与实测不符时脚本报错，不会生成文档。栏目数量取自 content8.py 写出的 fig/stats.json。
import glob
import json
import os
import sys
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.oxml.ns import qn

OUT = sys.argv[1]
N = json.load(open(sys.argv[2], encoding='utf8'))
ST = json.load(open(os.path.join(os.path.dirname(sys.argv[2]), 'stats.json'), encoding='utf8'))
BOOK, CHECK = sys.argv[3:5]
FG, TB, EX = N['fig'], N['tab'], N['ex']
PAGES = 0
if os.path.exists('build/p8.pdf'):
    from pypdf import PdfReader
    PAGES = len(PdfReader('build/p8.pdf').pages)


def rd(name, ext):
    for d in (BOOK, CHECK):
        f = f'{d}/{name}.{ext}'
        if os.path.exists(f):
            return open(f, encoding='utf8').read()
    raise FileNotFoundError(f'{name}.{ext}')


def wo(name, s=''):
    return rd(name, 'wout' + s)


def diag(name):
    return rd(name, 'wdiag')


NCHK = [0]


def chk(name, s, *texts):
    """断言实测输出中含有这些文字"""
    w = wo(name, s)
    for t in texts:
        assert t in w, (name, s, t, w)
        NCHK[0] += 1


def nchk(name, s, *texts):
    """断言实测输出中没有这些文字"""
    w = wo(name, s)
    for t in texts:
        assert t not in w, (name, s, t, w)
        NCHK[0] += 1


def dchk(name, *texts):
    """断言编译提示中含有这些文字"""
    w = diag(name)
    for t in texts:
        assert t in w, (name, t, w)
        NCHK[0] += 1


def ok(cond, what):
    assert cond, what
    NCHK[0] += 1


d = Document()
d.settings.element.find(qn('w:zoom')).set(qn('w:percent'), '100')  # 默认模板的 w:zoom 缺少必需的 w:percent，补上才能通过 OOXML 校验
for sec in d.sections:
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.2)
st = d.styles['Normal']
st.font.name = 'Times New Roman'
st.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
st.font.size = Pt(10.5)
for s in ('Heading 1', 'Heading 2', 'Title'):
    d.styles[s].font.color.rgb = RGBColor(0x1D, 0x4F, 0x91)
    d.styles[s].element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')


def h(t, lv=1):
    d.add_heading(t, lv)


def p(t):
    d.add_paragraph(t)


def li(t):
    d.add_paragraph(t, style='List Bullet')


def tbl(rows, widths=None):
    t = d.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = 'Table Grid'
    if widths:
        t.autofit = False
        for j, w in enumerate(widths):
            t.columns[j].width = Cm(w)
    for i, r in enumerate(rows):
        for j, c in enumerate(r):
            cell = t.cell(i, j)
            cell.text = c
            if widths:
                cell.width = Cm(widths[j])
            for para in cell.paragraphs:
                for run in para.runs:
                    run.font.size = Pt(9.5)
                    run.bold = i == 0
    d.add_paragraph()


NB = len([f for f in os.listdir(BOOK) if f.endswith('.c')])
NC = len([f for f in os.listdir(CHECK) if f.endswith('.c')])
nf, nt, ne = len(FG), len(TB), len(EX)
npg, npq = len(ST['practice']), sum(ST['practice'])
ok(ST['q'] == 17, '实训巩固 17 题')
ok(ST['aicard'] == 5 and ST['activity'] == 2 and ST['fun'] == 3, '栏目数量')
for f in glob.glob(f'{BOOK}/*.wret*') + glob.glob(f'{CHECK}/*.wret*'):
    ok(open(f, encoding='utf8').read().strip() == '0', f)            # 能运行的程序返回值都是 0
for f in glob.glob(f'{BOOK}/*.c') + glob.glob(f'{CHECK}/*.c'):
    src = open(f, encoding='utf8').read()
    ok('#include <stdio.h>' in src and '#include <math.h>' not in src and '#include <string.h>' not in src, f)

d.add_heading('项目八 封装可复用的函数 —— 编写说明与参考答案', 0)
p('供主编、作者和任课教师使用，不随学生用书发放。初稿，2026-11-30。')

h('零、本稿概况')
li('依据：客户框架《8项目八 封装可复用的函数.docx》（作者冯丽娜 15 条批注，其中 c4、c7、c8、c9、c13、c14 的批注内容写在批注所标的正文中）；体例、版式与项目二修订稿、项目三第三稿、项目四～七初稿一致（人物林小禾、C老师、小智；栏目、编号格式“1. /（1）/①”、程序书写风格相同）。')
li(f'规模：预览 PDF {PAGES} 页；图 {nf} 幅（图8-1～{FG["comic"]}），表 {nt} 个（表8-1～{TB["aitest"]}），例题 {ne} 个（例8-1～{EX["extern_demo"]}）；'
   f'课堂练习 {npg} 组 {npq} 题，课堂活动 {ST["activity"]} 个，趣味小站 {ST["fun"]} 个，AI 助学卡 {ST["aicard"]} 张，每个任务有技能训练 3 题和课堂验收 3 项，实训巩固 {ST["q"]} 题（第 17 题为挑战题）。')
li(f'程序：书中程序 {NB} 个、核对与参考程序 {NC} 个，共 {NB + NC} 个，全部在小熊猫C++ 3.4 自带的 MinGW-w64 GCC 11.5.0 中实测（见第三部分）。书中运行结果截图由实测输出生成，书中引用的编译器提示都取自实际编译结果。全部程序只用 stdio.h。')
li('“函数思维五件事”贯穿四个任务：做什么、需要什么数据、得到什么结果、在哪里怎样调用、要不要声明，分别对应函数名和函数体、形参、函数类型和 return、调用方式和实参、函数声明（落实批注 c4）。')
li('四色印刷：彩色图标取自 Microsoft Fluent Emoji（MIT 许可），其余插图为本书自绘，版面主色仍为 #1D4F91。')

h('参考课时（建议）')
tbl([['内容', '课时', '课堂组织建议'],
     ['情境导入；任务一 相关知识 1～3（示例、概述、定义）', '2', f'先让学生说一说“同一个公式写好几遍”的麻烦，再看{FG["why"]}；{FG["defn"]} 的四个组成部分让学生对照 parallel 逐一指认'],
     ['任务一 相关知识 4～5（调用、声明）与任务实施', '2', f'{FG["call"]} 的 4 步请学生复述；bad_nodecl.c 当堂编译，看一看“不声明”的后果；按{TB["card1"]} 的五件事设计 to_temp，再上机写 temp1.c'],
     ['任务一 技能训练、课堂验收；任务二 相关知识 1～2（传参过程、值传递）', '2', f'课堂活动“复印件和原件”放在{EX["swap_try"]} 之后，约 3 分钟；先让学生预测 swap_try.c 的输出再运行'],
     ['任务二 相关知识 3（地址传递）、任务实施、技能训练、课堂验收', '2', f'{EX["calib"]} 与{EX["swap_try"]} 对比着讲；按{TB["test2"]} 用两个阈值各测一次，体会“阈值作为参数传入”'],
     ['任务三 相关知识 1～2（嵌套调用、递归调用）', '2', f'{FG["nest"]}、{FG["rec"]} 配合板书；课堂活动“人体递归”约 5 分钟'],
     ['任务三 相关知识 3（典型应用、循环与递归）与任务实施', '2', f'汉诺塔先用 3 个硬币演示；先写循环巡检 patrol_loop.c，再改成递归 patrol_rec.c，对照{TB["loopvsrec"]} 小结'],
     ['任务三 拓展、技能训练、课堂验收；任务四 相关知识 1～3（全局、局部、同名）', '2', f'patrol_n.c 只演示；{FG["scope"]} 让学生用两种颜色的笔在程序上画出作用范围'],
     ['任务四 相关知识 4（存储类别）、任务实施、技能训练、课堂验收', '2', f'先运行 bug_global.c 重现问题，让学生按{TB["trace"]} 跟踪 t，再讨论“只改成局部变量行不行”；static_demo.c 当堂运行'],
     ['AI 升华、项目小结、实训巩固', '2', f'教师演示 bad_ai_first.c 的编译错误；分组用 3 组测试检验 ai_a.c～ai_c.c，填写{TB["aitest"]}；实训巩固作为课后作业'],
     ['合计', '18', '与项目七相同。课时紧张时可压缩到 16 课时：哥德巴赫猜想、汉诺塔只演示不上机，patrol_n.c 和各任务技能训练第 3 题留作课后作业']], [6.2, 1.2, 9.2])

h('一、编写依据与对客户框架的落实')
tbl([['客户框架 / 批注', '书中落实'],
     ['情境导入（批注 c0：把函数概述、定义声明调用、参数传递、嵌套和递归、作用域和存储类别都包括进去）',
      f'保留原文的实训背景和三项需求（个别语句调顺），补写林小禾遇到的四个问题，分别对应四个任务：同一段计算要写好几遍（函数的定义、调用、声明）、阈值不能写死（参数传递）、单路处理流程要被反复调用且路数会变（嵌套、递归、参数传路数）、上一路的温度“串”到这一路（作用域与存储类别）；小禾、C老师、小智三人对话点出“调用自己”“变量定义在哪里决定谁能用、活多久”；配{FG["scene"]}（3 路测试数据、线性关系和 60 ℃ 阈值，数据与各任务程序的测试数据一致）'],
     ['三维目标（c1）、知识导图（c2）', f'按成稿内容写出知识目标 6 条、能力目标 6 条、素养目标 4 条；按成稿内容绘制{FG["kmap"]}（与项目四～七同风格），作者如需手绘，可按其节点重画'],
     ['任务一 任务描述、任务分析', '原文保留，语句略作调整；任务分析表后补一段，说明为什么把换算公式写成函数'],
     ['任务一 相关知识 1～5（c3：举题目供课堂练习）',
      f'1. {EX["parallel"]} 计算两组并联电阻（{FG["why"]} 对比两种写法）；2. 函数概述 3 条、{TB["kinds"]} 函数的分类、趣味小站“printf 的‘家’在哪里”；3. 定义的一般形式、{FG["defn"]} 四个组成部分（对应框架括号中的函数类型、函数名、形参、函数体）、注意 4 条；4. 调用的一般形式、{FG["call"]} 调用过程、{TB["ways"]} 三种调用方式、{EX["ways3"]}、注意 3 条；5. 声明的一般形式、{EX["decl"]}、{FG["decl"]} 两种布局、不声明的后果（bad_nodecl.c 实测）。每个知识点后都有课堂练习，任务一共 4 组'],
     ['任务一 任务实施（第二步：数据和变量名给出，类型由学生完成；第三步：输入、处理的要求；c4：讲解函数思维要明确哪些点）',
      f'实施前先给出“函数思维五件事”（{TB["card1"]}），把框架“处理”中列出的 4 个大部分、3 种调用方式、参数、返回值、是否声明逐项落实，后三个任务都用这张表设计函数；第二步{TB["vars1"]} 只给出数据和变量名；第三步代码片段；完整程序 temp1.c；补{TB["test1"]}'],
     ['任务一 技能训练（再编写一个简单程序）', '按“补充完整 → 改一项需求 → 独立完成”三级：求电阻的功率 → 同时输出华氏温度（函数作参数的调用方式）→ 判断闰年的函数；课堂验收 3 项'],
     ['任务二 任务描述、任务分析', '原文保留；任务分析的“处理”补上“用返回值统计高温路数”，使判断函数的返回值真正被用到（框架要求函数有返回值）'],
     ['任务二 相关知识 1～3（c5：举题目供课堂练习）',
      f'1. 参数传递过程 4 步（{FG["pass"]}（a））；2. 值传递、{EX["swap_try"]}（{FG["pass"]}（b））、课堂活动“复印件和原件”；3. 地址传递：{EX["average"]} 读数组、{EX["calib"]} 改数组（{FG["arrpass"]}）、{TB["passcmp"]} 比较两种方式（说明 C 语言实质上都是值传递，数组名传的是首地址）、注意 3 条（含 sizeof 求不出实参数组长度，cp_sizeof.c 实测）；课堂练习 2 组'],
     ['任务二 任务实施（第三步侧重判断子函数；高温返回 ture 或 1，正常返回 false 或 0）',
      f'{TB["card2"]}；高温返回 1、正常返回 0（理由见第二部分）；{TB["vars2"]}；第三步代码片段为批量巡检部分；temp2.c 分别以 60 ℃、55 ℃ 运行，{TB["test2"]} 含“正好等于阈值”的数据'],
     ['任务二 技能训练', '求最高温度（数组作参数）→ 同时传入低温、高温阈值（落实任务名中的“高低温”）→ 统计及格人数；课堂验收 3 项'],
     ['任务三 任务描述、任务分析', '原文保留；任务分析三行合并为“单点查询 / 批量巡检（循环）/ 批量巡检（递归）”的写法，与前两个任务一致'],
     ['任务三 相关知识 1～3（c6：举题目供课堂练习）',
      f'1. 嵌套调用：{EX["comb"]} 组合数、{FG["nest"]}；2. 递归调用：递归关系与递归出口、{EX["fact_r"]}（输出每一层的调用和返回）、{FG["rec"]}、注意 3 条、趣味小站“函数调用和一摞书”（栈）；3. 典型应用：{EX["goldbach"]} 验证哥德巴赫猜想（嵌套）、{EX["hanoi"]} 汉诺塔（递归，{FG["hanoi"]}、趣味小站）；课堂练习 3 组、课堂活动“人体递归”'],
     ['任务三 任务实施（c7：讲解模块化编程、嵌套调用的好处）', f'{FG["modules"]} 函数调用关系图，随后一段写出模块化程序设计的 4 点好处；{TB["card3"]} 设计 record 和 check_probe；先写嵌套调用、循环巡检 patrol_loop.c'],
     ['任务三 递归调用（c8：比较循环结构和递归）', f'patrol 函数代替 for 循环（patrol_rec.c，{FG["patrolrec"]}）；相关知识中用{TB["loopvsrec"]} 从 6 个方面比较循环与递归，实施中再结合巡检程序说明'],
     ['任务三（c9：探头路数变为 5 路、10 路时不改代码）', '拓展：主函数读入路数 total，作为参数传给 patrol（patrol_n.c，实测 5 路）'],
     ['任务三 技能训练（框架写“巩固任务二学习的内容”）', '按任务三的内容设计：用递归求和 → 统计高温路数（check_probe 返回值）→ 用递归求最大公约数；课堂验收 3 项'],
     ['任务四 任务描述、任务分析（c10 附作者的程序；c11：分析的写法与其他任务不一致；c14：有没有更好的任务，与前边任务的框架一致）', '按前三个任务的框架重写，详见第二部分第①条'],
     ['任务四 相关知识 1～4（c12：举题目；框架“存储列表”“内容空间”；c13：突出本质和区别，一语点破）',
      f'按框架顺序：1. 全局变量（{EX["global_demo"]}、注意 2 条）；2. 局部变量（{EX["local_demo"]}、复合语句中的变量，bad_scope.c 实测）；3. 同名（{EX["same_name"]}、{FG["scope"]}）；4. 存储方式与存储类别：三个存储区、静态和动态存储方式（{FG["storage"]}），{TB["storage"]} 设“一语点破”一列，配{EX["static_demo"]}、{EX["extern_demo"]} 两个短例；课堂练习 2 组'],
     ['任务四 任务实施（寻找 bug，修复并验证）', f'先运行 bug_global.c 重现问题，用{TB["trace"]} 跟踪全局变量 t，找出两个原因；按框架“检查定义变量、调整输入处理输出”两步修复，并用静态局部变量给告警编号（patrol_fix.c，{TB["vars4"]}、{TB["test4"]} 含 0 V、5 V、5.01 V 边界值）；小智提示“谁要用它、它要活多久”'],
     ['任务四 技能训练（框架写“巩固任务二学习的内容”）', '按任务四的内容设计：生成记录编号（static）→ 统计告警总数（全局变量）→ 滚动平均值（静态局部变量）；课堂验收 3 项'],
     ['项目小结（框架只给标题）', f'按四个任务小结，{TB["evo"]} 比较四个任务的程序，附 7 条自查清单'],
     ['AI升华（框架只给标题）', f'“让判断函数真正‘可复用’”：AI 第一次给出的函数把 60 写死（bad_ai_first.c 编译报错，{FG["comic"]}）→ 四要素提问 → AI 给出 3 种写法 → 3 组测试（含正好等于阈值的边界数据，{TB["aitest"]}）→ 写法②用了 >=、写法③用全局变量 → 采用写法① → AI 使用小结 → 离开 AI 再做（判断低温的函数）'],
     ['实训巩固（框架只给标题）', '判断 5、选择 5、填空 2、读程序 1、找错 1、编程 2、挑战题 1，共 17 题']], [6, 10.6])
p('框架之外，按前几个项目的体例补充了：小智提示、注意、趣味小站 3 个、AI 助学卡 5 张、课堂活动 2 个、课堂验收、实训巩固 17 题。')

h('二、需要主编或作者确认的事项')
chk('bug_global', '', '2号探头：64.00 ℃，高温告警！', '告警记录：2号探头，电压6.00 V，温度64.00 ℃')
ok(not diag('bad_uninit').strip(), 'bad_uninit 无提示')
chk('patrol_fix', '', '2号探头：电压6.00 V超出范围，请重测')
li('① 任务四的设计（批注 c10、c11、c14）。框架说“在完成任务三的程序时”遇到数据串扰，但按任务三的写法（v 作参数、t 是 check_probe 中的局部变量）不会串扰；串扰出现在作者 c10 所附的程序中，原因有两个：xunjian 函数中电压不在 0～5 V 时没有任何处理，照样判断、记录；t 是全局变量，一直保存着上一路的温度。书中把任务四改为与前三个任务相同的框架：任务描述写林小禾在任务三程序的基础上做了两处修改（只在电压有效时换算；嫌参数多，把 v、t 改为全局变量），出现串扰，另外实训要求给告警编号；任务分析用同样的表格；任务实施先运行 bug_global.c 重现问题（2 号探头输入 6.00 V，却报告 64.00 ℃ 高温，并生成“电压6.00 V，温度64.00 ℃”的错误记录），跟踪 t 找出原因，再分两步修复。特别说明“只把 t 改为局部变量”不够：电压无效时 t 没有赋值，值不确定，而本书环境编译没有任何提示（bad_uninit.c 实测），所以还要在电压无效时提示重测并直接 return（patrol_fix.c）。请作者确认这一设计。')
li('② 作者 c10 程序中的另外几处，书中没有照搬，供作者参考：xunjian(int n, float v) 的形参 v 与全局变量 v 同名，函数中用的是形参（正好是任务四“同名”的知识点）；gao(int n, float t, int T) 的形参 T 与换算函数 T 同名，在 gao 中 T 指形参，函数 T 被“屏蔽”；阈值形参是 int 型，传不进 55.5 这样的阈值；全局变量 n 没有用到。书中的函数名都见名知义（to_temp、is_high、record、check_probe、patrol），阈值用 float 型。')
li('③ 任务二的标题“传递高低温阈值参数”：框架的任务描述只有高温阈值。书中正文按框架只做高温判断，低温阈值放在技能训练 2（check(n, t, low, high)）和“离开 AI 再做”（is_low）中，标题保留。如希望标题与正文完全对应，可改为“传递告警阈值参数”，请主编确定。')
li('④ 科学性修改：框架中“高温时返回 ture（或者 1），正常时返回 false（或者 0）”——C 语言没有 ture（应为 true），true/false 要包含 stdbool.h 才能使用，本书只用 stdio.h，所以统一返回 1/0，并回扣项目五“关系表达式成立为 1、不成立为 0”；“存储列表”改为“存储类别”，“内容空间”改为“内存空间”。常见教材中“main 函数不能被其他函数调用”的说法在 C 语言中不准确（C 标准允许，C++ 才禁止），书中写为“main 函数由系统调用，程序中不要去调用 main 函数”。')
li('⑤ 需要限定为“本书环境”的结论：漏写 return 时编译报错（小熊猫C++ 默认带 -Werror=return-type，C 标准本身不要求报错）；函数不能嵌套定义是 C 标准的规定，但本书环境的 GCC 作为扩展功能能编译嵌套定义的程序且没有提示（bad_nestdef.c 实测），书中明确“不要这样写”；局部变量没有赋值就使用，本书环境编译没有提示（bad_uninit.c）。')
li('⑥ 输入方式：框架没有规定。各程序先输入告警阈值，再选择模式（1 单点查询、2 批量巡检）；单点查询在一行中输入“编号 电压”，批量巡检每路一行；提示文字都以“请输入……：”“请选择……：”开头，见各程序。')
li('⑦ 递归程序的安全：没有递归出口的程序会耗尽栈空间、异常结束，书中只作说明，不运行演示，与前几个项目对死循环、未定义行为的处理一致。')
li('⑧ 需要核实的史实与数据：哥德巴赫 1742 年在给欧拉的信中提出猜想；陈景润的“1 + 2”（1966 年发表，1973 年发表详细证明）是目前最好的结果；卢卡斯 1883 年介绍汉诺塔并编写传说；2⁶⁴ − 1 ≈ 1.8 × 10¹⁹，每秒移动一次约需 5800 多亿年；宇宙年龄约 138 亿年。均为公开资料中的常见说法。')
li('⑨ AI 升华：AI 的 3 种写法是编写整理的示例（书中已注明“实际回答会有所不同”）；写法③“能用，但不采用”，与任务四“全局变量谁都能改、出了问题难查”呼应。')
li('⑩ 学习层级标签：与项目二～七一致，不使用“必会/跟着用/选学”标签。')
li('⑪ 与前面项目的衔接（依据项目二修订稿、项目三第三稿、项目四～七初稿）：项目二——标识符的命名规则、sizeof；项目三——闰年的判断规则、辗转相除法；项目五——关系表达式的值为 1 或 0、if…else if；项目六——for 循环、兔子数列；项目七——数组、数组名代表数组的首地址。前面项目定稿时如有改动，这些地方要同步检查。')
li('⑫ 运行结果截图：与项目三～七一致，只显示程序输出（带下划线的是键盘输入）。')
li(f'⑬ 版式：预览 PDF 由 LibreOffice 渲染（{PAGES} 页），Word 中打开分页会略有不同。数据表格设为表头行跨页重复、8 行以内的短表整表不跨页；程序跨页沿用 v4 规则（20 行以内的程序和待补充、待诊断练习整段排，更长的程序只在空行处分段），因此 main 函数较长的完整程序（temp2.c、patrol_fix.c 等）前后会留出一些空白；数值与单位（℃、V、Ω、W）之间用不换行空格。')

h('三、程序验证')
p(f'{NB + NC} 个程序分组放在配套资源中（另由参考答案挖空生成“待补充练习”4 个），分组见配套资源的使用说明。全部在小熊猫C++ 3.4 自带的 MinGW-w64 GCC 11.5.0（默认 Debug 编译选项，含 -Wall）下编译，能运行的都按配套的键盘输入运行，返回值都是 0。每个程序的编译提示、输入、输出见“程序验证记录.txt”。')
p('编译时有警告或错误的程序都是有意的错误示范（或书中说明了的写法），书中引用的提示均取自实际编译结果：')
WITH_DIAG = [('bad_nodecl', '函数定义在调用之后又没有声明'), ('bad_param', '形参没有写类型'), ('bad_ret', '有返回值的函数漏写 return'),
             ('mut_temp1', '课堂验收：把 to_temp 改成 void 型'), ('cp_sizeof', '在函数中用 sizeof 求形参数组的长度'),
             ('bad_scope', '在复合语句之外使用其中定义的变量'), ('bad_ai_first', 'AI 第一次给出的函数，调用时多传了阈值'),
             ('bad_q14', '实训巩固找错题'), ('bad_q14b', '找错题改正前两处错误后')]
for n, what in WITH_DIAG:
    lines = [ln for ln in diag(n).split('\n') if 'error' in ln or 'warning' in ln]
    ok(lines, n)
    li(f'{n}.c（{what}）：' + '；'.join(ln.split(': ', 1)[1] for ln in lines[:3]))
noisy = sorted(os.path.basename(f)[:-6] for f in glob.glob(f'{BOOK}/*.wdiag') + glob.glob(f'{CHECK}/*.wdiag')
               if open(f, encoding='utf8').read().strip())
ok(noisy == sorted(n for n, _ in WITH_DIAG), ('其余程序都没有编译提示', noisy))
for n in ('bad_nestdef', 'bad_uninit'):
    ok(not diag(n).strip(), n)
p('编译时没有任何提示、却是错误示范的程序：bad_nestdef.c（在 main 中定义函数，GCC 扩展允许）、bad_uninit.c（局部变量 t 在电压无效时没有赋值就使用）。书中据此说明“没有编译提示不等于程序正确”。')
p('本项目没有死循环和无出口的递归程序，不需要限时运行。')

h('四、参考答案')
h('任务一 · 课堂练习（函数概述）', 2)
li('1. main 函数；程序总是从 main 函数开始执行。')
li('2. 库函数（标准函数）；使用前用 #include 包含对应的头文件：printf、scanf 在 stdio.h 中，sqrt 在 math.h 中，strlen 在 string.h 中。')
li('3. ×（程序总是从 main 函数开始执行，与函数写在哪里无关）。')
h('任务一 · 课堂练习（函数的定义）', 2)
li('1. float area(float a, float b)')
dchk('bad_param', "unknown type name 'b'")
li('2. 形参 b 没有写类型，每个形参都要单独写出类型，改为 int add(int a, int b)；本书环境编译报错 unknown type name \'b\'（bad_param.c 实测）。')
chk('cp_cube', '', '27 -8')
li('3. int cube(int x) { return x * x * x; }（cp_cube.c 验证：cube(3) 为 27，cube(-2) 为 -8）。')
li('4. void；void。')
h('任务一 · 课堂练习（函数的调用）', 2)
chk('cp_max', '', '7\n50.00')
li('1. 7（先算 max(7, 5) 得 7，再算 max(3, 7)，cp_max.c 实测）。')
li('2. ① 函数调用语句　② 函数表达式　③ 函数参数。')
li('3. 实参是 100 和 100；形参 r1、r2 的值都是 100；返回值为 50.00（cp_max.c 实测）。')
li('4. 个数相同；类型一致（或能自动转换）；顺序一一对应，第 1 个实参传给第 1 个形参，依此类推。')
h('任务一 · 课堂练习（函数的声明）', 2)
li('1. float parallel(float r1, float r2); 或 float parallel(float, float);')
dchk('bad_nodecl', "implicit declaration of function 'parallel'", "conflicting types for 'parallel'")
li('2. 先给出警告 implicit declaration of function \'parallel\'，接着报错 conflicting types for \'parallel\'（bad_nodecl.c 实测）：编译器读到调用时假设 parallel 返回 int 型，与后面的定义冲突。')
li('3. stdio.h 中有 printf、scanf 等库函数的声明，#include 把这些声明放进程序，编译器读到调用时就知道这些函数的样子。')
h('任务一 · 任务实施', 2)
li('第二步定义变量：int mode, n, i; float v, t;（模式、编号、循环变量是整数；电压、温度要保留 2 位小数，用 float 型）。')
chk('temp1', '', '2号探头：电压2.75 V，温度64.00 ℃')
chk('temp1', '2', '1号探头：电压1.80 V，温度48.80 ℃', '2号探头：电压2.75 V，温度64.00 ℃', '3号探头：电压2.50 V，温度60.00 ℃')
chk('temp1', '3', '没有这种模式！')
li(f'{TB["test1"]} 实测：第 1 组输出“2号探头：电压2.75 V，温度64.00 ℃”；第 2 组 3 行，温度依次为 48.80、64.00、60.00 ℃；第 3 组输出“没有这种模式！”。')
h('任务一 · 技能训练', 2)
chk('power', '', '功率：1.44 W')
li('训练 1：① float（声明和定义两处都填）　② return u * u / r　③ power(u, r)。输入 12 和 100，功率 1.44 W。')
chk('temp1f', '', '华氏119.84度', '华氏147.20度', '华氏140.00度')
li('训练 2：参考程序 temp1f.c：增加声明 float to_f(float t); 和定义 float to_f(float t) { return 1.8 * t + 32; }，输出语句改为 printf("……，温度%.2f ℃，华氏%.2f度\\n", ……, t, to_f(t));。48.80、64.00、60.00 ℃ 分别为华氏 119.84、147.20、140.00 度。评分要点：to_f 的实参是换算出的摄氏温度 t；to_f 的调用直接写在 printf 中，是“函数参数”的调用方式。')
chk('leap', '', '1992 1996 2000 2004 2008 2012 2016 2020 2024 2028')
ok(rd('leap', 'in').split() == ['1990', '2030'], 'leap.in')
li('训练 3：参考程序 leap.c：is_leap 中 if ((y % 4 == 0 && y % 100 != 0) || y % 400 == 0) 返回 1，否则返回 0（判断规则见项目三）；main 中读入起止年份，循环中 if (is_leap(y)) 时输出 y。输入 1990 2030，输出 1992～2028 的 10 个闰年。评分要点：函数返回 1 或 0；调用写在 if 的条件中。')
h('任务一 · 课堂验收', 2)
li('1. 函数类型、函数名、形式参数表、函数体；temp1.c 中 to_temp 的函数类型是 float，函数名是 to_temp，形参是 float v，函数体是 { return 20 + v * 16; }。')
li('2. 函数调用语句、函数表达式、函数参数（例子见表8-2）。第 5 行是函数声明，不能删：to_temp 定义在 main 之后，删去后本书环境先给出 implicit declaration 警告，再报错 conflicting types（与 bad_nodecl.c 相同）。')
dchk('mut_temp1', 'void value not ignored as it ought to be')
li('3. 改成 void 型后，t = to_temp(v); 编译报错 void value not ignored as it ought to be（mut_temp1.c 实测，两处调用都报错）：void 型函数没有返回值，不能用在表达式中。')

h('任务二 · 课堂练习（值传递）', 2)
chk('cp_val', '', '10 5')
li('1. 10 5（f 中输出的是形参 x 乘 2 后的 10；主函数中的 a 仍是 5，cp_val.c 实测）。')
li('2. ×（实参和形参同名，也是两个不同的变量，各有各的存储单元）。')
li('3. 调用时只是把 a、b 的值复制给 swap 的形参，swap 交换的是形参（复印件），主函数中的 a、b（原件）不受影响；swap 返回后，形参就被释放了。')
h('任务二 · 课堂练习（地址传递）', 2)
chk('cp_arr', '', '2 4 6')
ok(wo('cp_arr').strip().split('\n')[-1].strip() == '2', 'cp_arr b[0]')
li('1. 2 4 6（数组名作参数，dbl 修改的就是 b 的元素，cp_arr.c 实测）。')
li('2. 2：数组元素 b[0] 作实参是值传递，inc 中 x++ 只改了形参（cp_arr.c 实测）。')
chk('cp_sum', '', '172.80')
li('3. float sum_of(float t[], int n) { float s = 0; int i; for (i = 0; i < n; i++) { s = s + t[i]; } return s; }（cp_sum.c 用 48.80、64.00、60.00 验证，和为 172.80）。')
chk('cp_sizeof', '', '主函数中：12', '函数中：8')
dchk('cp_sizeof', "'sizeof' on array function parameter 't' will return size of 'float *'")
li('4. 不能：形参数组实际上只是一个地址，本书环境中函数里的 sizeof(t) 得 8，而主函数中得 12，编译时还有警告（cp_sizeof.c 实测）。数组的长度要另用参数传入。')
li('课堂活动“复印件和原件”：同学改的是自己抄的那张纸，老师的纸仍是 3——值传递；老师把原纸交给同学改，收回来就是 5——数组名作参数时，函数改的就是原来的数组。')
h('任务二 · 任务实施', 2)
li('第二步定义变量：float limit;（阈值可能有小数，如 55.5）int count = 0;（高温路数，累加前必须为 0）。')
chk('temp2', '', '1号探头：48.80 ℃，正常', '2号探头：64.00 ℃，高温告警！', '3号探头：60.00 ℃，正常', '高温探头共1路')
chk('temp2', '2', '1号探头：48.80 ℃，正常', '3号探头：60.00 ℃，高温告警！', '高温探头共2路')
chk('temp2', '3', '2号探头：64.00 ℃，高温告警！')
li(f'{TB["test2"]} 实测：阈值 60 ℃ 时只有 2 号高温，共1路；阈值 55 ℃ 时 2、3 号高温，共2路；单点查询 2 号 64.00 ℃ 高温告警。阈值为 60 ℃ 时 3 号探头正好 60.00 ℃，判为正常。')
h('任务二 · 技能训练', 2)
chk('max_arr', '', '最高温度：64.00 ℃')
li('训练 1：① t[i] > m　② return m　③ max_of(t, 3)。输出“最高温度：64.00 ℃”。')
chk('temp2lh', '', '1号探头：23.20 ℃，低温告警！', '2号探头：64.00 ℃，高温告警！', '3号探头：48.80 ℃，正常')
li('训练 2：参考程序 temp2lh.c：int check(int n, float t, float low, float high)，if (t > high) 输出高温告警、返回 1；else if (t < low) 输出低温告警、返回 -1；否则输出正常、返回 0。主函数读入两个阈值，调用时依次传入编号、温度、低温阈值、高温阈值。阈值 25 ℃、60 ℃，电压 0.20、2.75、1.80 V 时，依次为低温告警、高温告警、正常。评分要点：实参与形参的顺序一致；三种情况各有一个 return。')
chk('pass_cnt', '', '及格人数：4')
ok(rd('pass_cnt', 'in').split() == ['58', '72', '90', '45', '66', '81', '60'], 'pass_cnt.in')
li('训练 3：参考程序 pass_cnt.c：int count_pass(int s[], int n, int line)，循环中 s[i] >= line 时计数加 1，返回计数。输入 58 72 90 45 66 81、及格线 60，及格人数 4。评分要点：数组作参数时实参只写数组名；“不低于”用 >=。')
h('任务二 · 课堂验收', 2)
li('1. 值传递：实参的值复制给形参，形参改变不影响实参，如 swap_try.c；地址传递：数组名作参数，传的是首地址，函数中修改数组元素就是修改实参数组，如 calib.c。')
li('2. 实参（编号、温度、阈值）依次传给形参 n、t、limit；单点查询不用返回值，批量巡检把返回值（1 或 0）累加到 count，得到高温路数。')
chk('mut_temp2', '', '高温探头共1路')
ok(rd('mut_temp2', 'in').split()[0] == '55', 'mut_temp2 用阈值 55')
li('3. 阈值 55 ℃ 的那组数据暴露了问题：改成 t > 60 后，阈值 55 ℃ 时 3 号探头 60.00 ℃ 仍判为正常，高温路数只有 1 路（mut_temp2.c 实测）。只用阈值 60 ℃ 测试，结果完全正确，发现不了问题。')

h('任务三 · 课堂练习（嵌套调用）', 2)
li('1. c 结束后返回到 b 中调用 c 的地方，b 接着往下执行；b 结束后返回到 a 中调用 b 的地方。')
chk('cp_nest', '', '25')
li('2. 25（sq(3) + sq(4) = 9 + 16，cp_nest.c 实测）。')
li('3. √')
h('任务三 · 课堂练习（递归调用）', 2)
li('1. 递归出口。没有出口时函数无休止地调用自己，存放调用信息的存储空间（栈）耗尽，程序异常结束。')
chk('cp_age', '', '第5个人18岁')
li('2. int age(int n) { if (n == 1) { return 10; } return age(n - 1) + 2; }，age(5) 为 18（cp_age.c 实测）。')
chk('cp_rec', '', '1 2 3', '3 2 1')
li('3. ① 1 2 3（先递归到 p(0)，返回时依次输出 1、2、3）　② 3 2 1（先输出再递归）（cp_rec.c 实测）。')
chk('cp_fib', '', '55')
li('4. int fib(int n) { if (n == 1 || n == 2) { return 1; } return fib(n - 1) + fib(n - 2); }，fib(10) 为 55（cp_fib.c 实测）。')
h('任务三 · 课堂练习（典型应用）', 2)
chk('cp_hanoi4', '', '15')
li('1. 15 次（2⁴ − 1；cp_hanoi4.c 统计移动次数实测）。')
chk('cp_gold100', '', '100 = 3 + 97')
li('2. 100 = 3 + 97（cp_gold100.c 实测：split 从最小的素数开始找，找到第一组就返回）。')
chk('cp_sum2', '', '5050 5050')
li('3. 参考程序 cp_sum2.c：循环 int sum_loop(int n) { int s = 0, i; for (i = 1; i <= n; i++) { s = s + i; } return s; }；递归 int sum_rec(int n) { if (n == 1) { return 1; } return n + sum_rec(n - 1); }。n 为 100 时都得 5050。')
li('课堂活动“人体递归”：一个个往后问是递推，答案一个个往回传是回归；第 4 位同学知道 1! = 1，是递归出口，所以不用再问别人。')
h('任务三 · 任务实施', 2)
li('第二步定义变量：float limit;（main 中）float t;（check_probe 中，只在处理这一路时使用）。')
chk('patrol_loop', '', '2号探头：64.00 ℃，高温告警！\n告警记录：2号探头，电压2.75 V，温度64.00 ℃')
ok(wo('patrol_loop').count('告警记录') == 1, 'patrol_loop 1 条')
chk('patrol_loop', '2', '告警记录：2号探头，电压2.75 V，温度64.00 ℃')
ok(wo('patrol_rec') == wo('patrol_loop'), '递归与循环输出相同')
chk('patrol_rec', '2', '告警记录：2号探头，电压2.75 V，温度64.00 ℃', '告警记录：3号探头，电压2.50 V，温度60.00 ℃')
chk('patrol_n', '', '告警记录：2号探头，电压2.75 V，温度64.00 ℃', '告警记录：4号探头，电压3.20 V，温度71.20 ℃', '5号探头：34.40 ℃，正常')
ok(wo('patrol_n').count('告警记录') == 2, 'patrol_n 2 条')
li(f'{TB["test3"]} 实测：第 1、2 组都只有 2 号探头输出 1 条告警记录；第 3 组（递归版本，阈值 55 ℃）2、3 号各 1 条；第 4 组 5 路中 2 号（64.00 ℃）、4 号（71.20 ℃）各 1 条。递归版本与循环版本在阈值 60 ℃ 时的输出完全相同（patrol_rec.c、patrol_loop.c 实测）。')
h('任务三 · 技能训练', 2)
chk('sum_r', '', '1+2+…+100 = 5050')
li('训练 1：① n == 1　② return 1　③ n + sum(n - 1)。输入 100，输出 5050。')
chk('patrol_cnt', '', '高温探头共2路')
li('训练 2：参考程序 patrol_cnt.c：check_probe 改为 int 型，if (is_high(n, t, limit)) 时调用 record 并 return 1，否则 return 0；主函数中 count = count + check_probe(i, v, limit);，循环后输出 count。阈值 55 ℃ 时共2路。')
chk('gcd_r', '', '84和36的最大公约数是12')
li('训练 3：参考程序 gcd_r.c：int gcd(int a, int b) { if (b == 0) { return a; } return gcd(b, a % b); }。输入 84 36，最大公约数 12。评分要点：递归出口 b == 0；每次调用余数变小，逐步接近出口。')
h('任务三 · 课堂验收', 2)
li(f'1. 调用关系见{FG["modules"]}：main 调用 check_probe，check_probe 依次调用 to_temp、is_high，高温时调用 record。好处任答两点：每个函数只做一件事，容易写、容易读；可以单独测试、单独修改；可以多处调用，代码不重复；便于分工合作。')
li('2. 递归关系和递归出口。patrol 的递归出口是 i > total（各路都巡检完了），递归关系是处理完第 i 路后调用 patrol(i + 1, total, limit) 巡检下一路。')
chk('mut_patrol', '', '告警记录：1号探头，电压1.80 V，温度48.80 ℃', '告警记录：3号探头，电压2.50 V，温度60.00 ℃')
li('3. 去掉 if 后，正常的 1、3 号探头也输出了告警记录（mut_patrol.c 实测）：record 只应在 is_high 返回 1 时调用。')

h('任务四 · 课堂练习（全局变量与局部变量）', 2)
chk('cp_scope', '', '2 1 3 1')
li('1. 2 1 3 1（f 中输出局部变量 x 的 2；main 中输出全局变量 x 的 1；复合语句中局部变量 x 为 3；离开复合语句又是全局变量 x 的 1，cp_scope.c 实测）。')
chk('cp_init0', '', '0 0.00')
li('2. 没有赋初值的全局变量自动为 0（cp_init0.c 实测 int 型输出 0、float 型输出 0.00）；局部变量没有赋初值时，值是不确定的。')
li('3. 任何函数都能改变全局变量，出了问题很难查出是谁改的；函数依赖全局变量，就不能单独拿到别的程序中使用。能用局部变量和参数解决的，就不用全局变量。')
h('任务四 · 课堂练习（变量的存储方式）', 2)
chk('cp_static', '', '4 6 8')
li('1. 4 6 8（s 是静态局部变量，依次为 2、4、6；a 是自动变量，每次都是 2，cp_static.c 实测）。')
li('2. 自动变量每次调用都重新创建、重新赋初值，函数返回就消失；静态局部变量只创建一次，值在两次调用之间保留。')
li('3. √')
li('4. extern 用来声明在后面或其他文件中定义的全局变量，使它在声明处之后也能使用；extern 只是声明，不另外分配存储单元。')
h('任务四 · 任务实施', 2)
li(f'第一步（{TB["vars4"]}）存储类别：v——自动变量（main 中的局部变量；传给 check_probe 的形参 v 也是自动变量）；t——自动变量；no——静态局部变量（static）。')
chk('patrol_fix', '', '1号探头：64.00 ℃，高温告警！\n告警1：1号探头，电压2.75 V，温度64.00 ℃', '2号探头：电压6.00 V超出范围，请重测', '3号探头：48.80 ℃，正常')
nchk('patrol_fix', '', '告警2')
chk('patrol_fix', '2', '告警1：1号探头，电压2.75 V，温度64.00 ℃', '告警2：2号探头，电压2.50 V，温度60.00 ℃', '3号探头：电压-0.30 V超出范围，请重测')
chk('patrol_fix', '3', '1号探头：20.00 ℃，正常', '2号探头：100.00 ℃，高温告警！', '告警1：2号探头，电压5.00 V，温度100.00 ℃', '3号探头：电压5.01 V超出范围，请重测')
li(f'{TB["test4"]} 实测：第 1 组 2 号提示“电压6.00 V超出范围，请重测”，只有 1 号的告警1；第 2 组告警1、告警2，3 号 -0.30 V 提示超出范围；第 3 组 0 V 为 20.00 ℃ 正常，5 V 为 100.00 ℃ 告警1，5.01 V 提示超出范围（边界值 0、5 都属于有效范围）。')
h('任务四 · 技能训练', 2)
chk('next_id', '', '新记录的编号：1001\n新记录的编号：1002\n新记录的编号：1003')
li('训练 1：① static　② id++（或 id = id + 1）　③ next_id()。去掉 static 后，每次都输出 1001。')
chk('patrol_total', '', '告警2：2号探头', '本次巡检共2条告警')
li('训练 2：参考程序 patrol_total.c：定义全局变量 int alarm_total = 0;，record 中 alarm_total++;，main 中批量巡检结束后输出“本次巡检共%d条告警”。阈值 55 ℃，电压 2.75、2.50、-0.30 V 时共2条。说明：也可以让 check_probe、patrol 层层返回告警数，不用全局变量，但写法较繁琐，本题按题意用全局变量。')
chk('avg_run', '', '目前的平均温度：48.80 ℃', '目前的平均温度：56.40 ℃', '目前的平均温度：57.60 ℃', '目前的平均温度：56.20 ℃')
li('训练 3：参考程序 avg_run.c：float avg_now(float x) { static float sum = 0; static int n = 0; sum = sum + x; n++; return sum / n; }。依次输入 48.8、64、60、52，平均值依次为 48.80、56.40、57.60、56.20 ℃。评分要点：sum 和 n 都要用 static，否则每次都重新从 0 开始。')
h('任务四 · 课堂验收', 2)
li('1. 全局变量从定义处到文件末尾都有效；局部变量只在定义它的函数（或复合语句）内有效；同名时，在局部变量的作用范围内局部变量有效，全局变量被屏蔽。')
li('2. 自动变量每次调用都重新创建，静态局部变量只创建一次、值一直保留；no 要在多次调用 record 之间累加，又只在 record 中使用，所以用 static。')
chk('mut_fix', '', '告警1：1号探头', '告警1：2号探头')
li('3. 去掉 static 后，两条告警都编号为“告警1”（mut_fix.c 实测）：no 成了自动变量，每次调用都重新赋初值 0。')

h(f'AI 升华 · {TB["aitest"]} 的依据与离开 AI 再做', 2)
dchk('bad_ai_first', "too many arguments to function 'is_high'")
li('发现问题：bad_ai_first.c 编译报错 too many arguments to function \'is_high\'（AI 给出的 is_high 只有一个形参）。')
for n in ('ai_a', 'ai_c'):
    chk(n, '', '2号探头：64.00 ℃，高温', '3号探头：60.00 ℃，正常')
    chk(n, '3', '1号探头：64.00 ℃，正常', '2号探头：68.00 ℃，高温', '3号探头：48.80 ℃，正常')
for n in ('ai_a', 'ai_b', 'ai_c'):
    chk(n, '2', '1号探头：48.80 ℃，正常', '2号探头：64.00 ℃，高温', '3号探头：60.00 ℃，高温')
chk('ai_b', '', '3号探头：60.00 ℃，高温')
chk('ai_b', '3', '1号探头：64.00 ℃，高温')
ok(rd('ai_a', 'in').split()[0] == '60' and rd('ai_a', 'in2').split()[0] == '55' and rd('ai_a', 'in3').split()[0] == '64', 'ai 测试阈值')
li(f'{TB["aitest"]}：ai_a.c、ai_c.c 3 组全部正确；ai_b.c 测试 2 正确，测试 1 把正好等于 60 ℃ 阈值的 60.00 ℃ 判为高温、测试 3 把正好等于 64 ℃ 阈值的 64.00 ℃ 判为高温（逐组实测，见程序验证记录）。ai_c.c 结果正确，但阈值放在全局变量中，书中说明“能用，但不采用”。')
chk('cp_more', '', '1号探头：23.20 ℃，低温', '2号探头：25.00 ℃，正常', '3号探头：60.00 ℃，正常', '4号探头：64.00 ℃，高温')
ok(rd('cp_more', 'in').split() == ['25', '60', '0.20', '0.3125', '2.50', '2.75'], 'cp_more.in')
li('离开 AI 再做：参考程序 cp_more.c：int is_low(float t, float limit) { return t < limit; }；主函数读入低温、高温阈值，循环中先 if (is_high(t, high)) 输出高温，else if (is_low(t, low)) 输出低温，否则输出正常。测试数据：阈值 25 ℃、60 ℃，电压 0.20 V（23.20 ℃，低温）、0.3125 V（正好 25.00 ℃，正常）、2.50 V（正好 60.00 ℃，正常）、2.75 V（64.00 ℃，高温）。')

h('实训巩固', 2)
li('1. ×（有且只有一个 main 函数）　2. √　3. √　4. ×（C 标准不允许；本书环境的 GCC 作为扩展能编译，见 bad_nestdef.c，但不要这样写）　5. √（静态局部变量在程序开始运行时就赋好初值，只赋一次）')
chk('cp_q', '', '第7题：5', '第9题：10')
li('6. C（A 的 b 没有类型，B 不能用分号分隔，D 没有写类型）　7. B（f(1) = 2，f(2) = 5）　8. B　9. C（4 + 3 + 2 + 1 + 0 = 10）　10. C（7、9 两题由 cp_q.c 实测）')
li('11. 函数名；形式参数表（形参）。　12. 全局变量；局部变量（两空顺序可互换）；auto（自动）。')
chk('cp_q13', '', '6 4')
li('13. 6 4（s 是静态局部变量，依次为 1、3、6，最后一次的返回值 6 赋给 r；全局变量 g 依次减去 1、2、3，为 4）。')
dchk('bad_q14', "implicit declaration of function 'to_temp'", "conflicting types for 'to_temp'", "expected identifier or '(' before '{' token")
dchk('bad_q14b', 'control reaches end of non-void function')
chk('cp_q14c', '', '温度：64.00 ℃')
chk('cp_q14c', '2', '温度：48.00 ℃')
chk('fix_q14', '', '温度：48.80 ℃')
ok(rd('fix_q14', 'in').strip() == '1.80' and rd('cp_q14c', 'in2').strip() == '1.80', '找错题输入')
li('14. 4 处错误：① 第 11 行调用 to_temp 之前没有声明（定义写在 main 之后），在 main 之前加 float to_temp(float v);；② 第 16 行函数首部后面多了分号，删去；③ 函数类型 int 应为 float，否则温度的小数部分丢失；④ 函数中没有 return t;。编译实测：第一次编译给出 ① 的 implicit declaration 警告和 conflicting types 报错，以及 ② 的 expected identifier or \'(\' before \'{\' token 报错；改正 ①② 后（bad_q14b.c）报错 control reaches end of non-void function，即 ④；改正 ④ 后编译通过，但输入 1.80 时输出 48.00 ℃（cp_q14c.c 实测），这是 ③——int 型的返回值把 48.80 截成了 48，而输入 2.75 时恰好是 64.00，看不出问题。全部改正后（fix_q14.c）输入 1.80 输出 48.80 ℃。讲评时强调：编译器发现不了 ③，要靠测试数据。')
chk('cp_q15', '', '2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97', '共25个')
li('15. 参考程序 cp_q15.c：int is_prime(int n)：for (i = 2; i < n; i++) 中 n % i == 0 时返回 0，循环结束返回 1。main 中对 2～99 逐个调用（1 不是素数，不必判断），输出 25 个素数。')
chk('cp_q16', '', '平均电压：2.23 V')
ok(rd('cp_q16', 'in').split() == ['1.80', '2.75', '2.50', '3.20', '0.90'], 'cp_q16.in')
li('16. 参考程序 cp_q16.c：float average(float a[], int n)，循环求和后返回 sum / n。输入 1.80 2.75 2.50 3.20 0.90，平均电压 2.23 V。')
chk('cp_q17', '', '6202')
li('17. 参考程序 cp_q17.c：void rev(int n) { printf("%d", n % 10); if (n / 10 > 0) { rev(n / 10); } }，递归出口是 n / 10 为 0（只剩一位）。输入 2026，输出 6202。')
d.save(OUT)
open('build/asserts.txt', 'w').write(str(NCHK[0]))
print('notes ok', PAGES, 'asserts', NCHK[0])
