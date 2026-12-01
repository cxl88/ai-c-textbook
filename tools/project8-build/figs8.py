# 项目八插图：生成 fig/figs.html（每张图一个 id），再用 shot.js 截成 PNG
# 版式元素只用主色系：#1D4F91 主色、#153A6B 深、#4A75AE 中、#C5D3E7 浅线、#E8EEF7 浅底，加黑灰；
# 强调用红色 #D0312D（与项目四～七相同）；彩色只出现在图标（Fluent Emoji，MIT）中
# 图中的电压、温度与书中程序的实测输入、输出相同（1.80、2.75、2.50 V → 48.80、64.00、60.00 ℃）
exec(open('base4.py', encoding='utf8').read())

figs = {}
RED = '#D0312D'
GRY = '#7F7F7F'
PINK = '#FBE3E2'
K1, K2, K3 = C, '#2F8F5B', '#B86E00'          # 定义各部分的标注色
PROBES = [('1.80', '48.80', '正常'), ('2.75', '64.00', '高温告警'), ('2.50', '60.00', '正常')]


def chip(x, y, w, h, s, fill=C, color='#fff', size=9, weight=700, rx=None, stroke='none', mono=False):
    rx = h / 2 if rx is None else rx
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
            + mtext(x + w / 2, y + h / 2, s, size, color, weight, mono=mono))


def arrow(pts, color=M, width=1.4, dash=False):
    d = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts)
    da = ' stroke-dasharray="4 3"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" marker-end="url(#ar)"{da}/>'


def rarrow(pts, width=1.5, dash=False):
    """红色箭头（箭头也是红色）"""
    d = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts)
    da = ' stroke-dasharray="4 3"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="{width}" marker-end="url(#arr)"{da}/>'


REDMK = f'<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker></defs>'


def seg(pts, color=M, width=1.4, dash=False):
    d = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts)
    da = ' stroke-dasharray="4 3"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{da}/>'


def code_lines(x, y, lines, size=9.6, lh=15, color='#1F1F1F', weight=400):
    return ''.join(f'<text x="{x}" y="{y + i * lh:.1f}" font-size="{size}" fill="{color}" font-weight="{weight}" font-family="{MONO}" xml:space="preserve">{esc(s)}</text>'
                   for i, s in enumerate(lines))


def num(x, y, k, fill=RED, r=7.5, size=9):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>' + mtext(x, y, str(k), size, '#fff', 700)


def cell(x, y, w, h, s, fill='#fff', stroke=C, color='#1F1F1F', size=9.6, mono=False, weight=400, sw=1, dash=False):
    da = ' stroke-dasharray="3 2"' if dash else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
            + (mtext(x + w / 2, y + h / 2, s, size, color, weight, mono=mono) if s else ''))


def frame(x, y, w, h, fill='#fff', stroke=C, sw=1.2, dash=False, rx=5):
    da = ' stroke-dasharray="4 3"' if dash else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'


# ================================================================== 图8-1 情境：多路温度传感器采集实训台
def f_scene():
    W, H = 520, 262
    o = [chip(10, 6, 220, 24, '多路温度传感器采集实训台', size=10.5),
         chip(240, 6, 270, 24, '电压 0～5 V → 温度 20～100 ℃：T = 20 + V × 16', fill=BG, color=D, stroke=C, size=9.2)]
    # 左：3 路探头的测量记录（书中程序的测试数据）
    x0, y0 = 10, 42
    cw = [70, 56, 62, 72]
    x = x0
    for w, s in zip(cw, ['探头', '电压（V）', '温度（℃）', '判定']):
        o.append(cell(x, y0, w, 24, s, C, C, '#fff', 9.2, weight=700))
        x += w
    for k, (v, t, st) in enumerate(PROBES):
        y = y0 + 24 + k * 34
        hot = st != '正常'
        o.append(cell(x0, y, cw[0], 34, '', BG, C) + img('thermometer', x0 + 5, y + 5, 24) + mtext(x0 + 32, y + 17, f'{k + 1}号', 9.6, D, 700, 'start'))
        x = x0 + cw[0]
        for w, s, mono in ((cw[1], v, True), (cw[2], t, True), (cw[3], st, False)):
            o.append(cell(x, y, w, 34, s, '#fff', C, RED if hot else '#1F1F1F', 9.6, mono=mono, weight=700 if hot else 400))
            x += w
    o.append(mtext(x0, y0 + 24 + 3 * 34 + 16, '3号探头正好 60.00 ℃：不高于阈值，判为正常', 8.6, GRY, 400, 'start'))
    # 右：电压与温度的线性关系、告警阈值
    gx0, gy0, sx, sy = 322, 176, 34, 1.5

    def P(v, t):
        return gx0 + v * sx, gy0 - (t - 20) * sy
    o.append(arrow([(gx0, gy0), (508, gy0)], D, 1.2) + arrow([(gx0, gy0), (gx0, 46)], D, 1.2))
    for v in range(6):
        px, _ = P(v, 20)
        o.append(seg([(px, gy0), (px, gy0 + 3)], D, 1) + mtext(px, gy0 + 11, str(v), 8, '#4D4D4D'))
    for t in (20, 60, 100):
        _, py = P(0, t)
        o.append(seg([(gx0 - 3, py), (gx0, py)], D, 1) + mtext(gx0 - 6, py, str(t), 8, '#4D4D4D', 400, 'end'))
    o.append(mtext(508, gy0 + 24, '电压（V）', 8.4, D, 700, 'end') + mtext(gx0 + 6, 46, '温度（℃）', 8.4, D, 700, 'start'))
    _, pt = P(0, 60)
    o.append(seg([(gx0, pt), (506, pt)], RED, 1.2, True) + mtext(506, pt - 8, '告警阈值 60 ℃', 8.6, RED, 700, 'end'))
    o.append(seg([P(0, 20), P(5, 100)], C, 2))
    o.append(mtext(330, 66, '高于 60 ℃：高温告警', 8.4, RED, 700, 'start') + mtext(506, 160, '不高于 60 ℃：正常', 8.4, GRY, 400, 'end'))
    for (v, t, st), (dx, dy, anc) in zip(PROBES, ((-7, -9, 'end'), (-8, -12, 'end'), (7, 12, 'start'))):
        px, py = P(float(v), float(t))
        hot = st != '正常'
        k = PROBES.index((v, t, st)) + 1
        o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.6" fill="{RED if hot else C}"/>')
        o.append(mtext(px + dx, py + dy, f'{k}号 {t}', 8.4, RED if hot else D, 700, anc))
    # 下：程序要满足的三项需求
    items = [('批量巡检', '录入 3 路电压，高温时记录告警'), ('单点查询', '录入某一路的电压，立即判断'), ('阈值可调', '阈值运行时传入，不改程序')]
    for k, (t1, t2) in enumerate(items):
        bx = 10 + k * 170
        o.append(f'<rect x="{bx}" y="212" width="162" height="44" rx="4" fill="#fff" stroke="{L}" stroke-width="1"/>')
        o.append(num(bx + 14, 226, k + 1, C))
        o.append(mtext(bx + 26, 226, t1, 9.6, D, 700, 'start') + mtext(bx + 10, 245, t2, 8.4, '#1F1F1F', 400, 'start'))
    return svgwrap(W, H, ''.join(o))


figs['f_scene'] = f_scene()


# ================================================================== 图8-2 知识导图
def kmap():
    tasks = [("任务一 封装传感器换算函数", ["函数应用示例：计算并联电阻", "函数概述：库函数与自定义函数", "函数的定义：四个组成部分", "函数的调用：三种方式", "函数的声明", "任务实施：to_temp 换算函数"]),
             ("任务二 传递高低温阈值参数", ["参数传递：实参的值复制给形参", "值传递：形参变，实参不变", "地址传递：数组作函数参数", "任务实施：阈值传给 is_high"]),
             ("任务三 编写模块化轮巡程序", ["函数的嵌套调用", "函数的递归调用：递归出口", "典型应用：哥德巴赫猜想、汉诺塔", "模块化程序设计；循环与递归", "任务实施：check_probe、递归巡检"]),
             ("任务四 区分变量存储作用域", ["全局变量、局部变量", "全局变量与局部变量同名", "存储方式：静态存储、动态存储", "auto、static、register、extern", "任务实施：修复数据串扰、告警编号"]),
             ("AI升华 让判断函数真正“可复用”", ["用边界值测试检验 AI 的函数", "离开 AI 再做：判断低温的函数"])]
    y = 14
    centers, lines, texts, dots = [], [], [], []
    for name, leaves in tasks:
        ys = [y + 20 * i for i in range(len(leaves))]
        c = (ys[0] + ys[-1]) / 2
        centers.append(c)
        for ly, t in zip(ys, leaves):
            lines.append(f'<path d="M332 {c} C344 {c} 344 {ly} 358 {ly}"/>')
            texts.append(f'<text x="363" y="{ly + 3.4}">{esc(t)}</text>')
            dots.append(f'<circle cx="358" cy="{ly}" r="1.8"/>')
        y = ys[-1] + 30
    H = y - 14
    mid = (centers[0] + centers[-1]) / 2
    for c in centers:
        lines.append(f'<path d="M128 {mid} C150 {mid} 150 {c} 168 {c}"/>')
    boxes = []
    for (name, _), c in zip(tasks, centers):
        boxes.append(f'<rect x="168" y="{c - 15}" width="164" height="30" rx="3" fill="{BG}" stroke="{C}" stroke-width="0.8"/><text x="250" y="{c + 3.6}" fill="{D}">{esc(name)}</text>')
    return f'''<svg viewBox="0 0 560 {H}" width="560" height="{H}" font-family="{FONT}">
<g stroke="#9DB3D3" stroke-width="1.3" fill="none">{''.join(lines)}</g>
<rect x="8" y="{mid - 25}" width="120" height="50" rx="4" fill="{C}"/>
<text x="68" y="{mid - 4}" fill="#fff" font-size="13" font-weight="700" text-anchor="middle">项目八</text>
<text x="68" y="{mid + 14}" fill="#fff" font-size="10.5" text-anchor="middle">封装可复用的函数</text>
<g font-size="9.6" font-weight="700" text-anchor="middle">{''.join(boxes)}</g>
<g font-size="9.4" fill="#1F1F1F">{''.join(texts)}</g>
<g fill="{C}">{''.join(dots)}</g></svg>'''


figs['f_kmap'] = kmap()


# ================================================================== 图8-3 为什么需要函数
def f_why():
    W, H = 520, 226
    o = [chip(10, 6, 236, 24, '不用函数：同样的公式写好几遍', fill=BG, color=D, stroke=C, size=10, rx=4),
         frame(10, 38, 236, 140, '#fff', L, 1, rx=4),
         code_lines(22, 62, ['r = 100 * 100 / (100 + 100);', 'printf("%.2f Ω\\n", r);', 'r = 220 * 330 / (220 + 330);', 'printf("%.2f Ω\\n", r);'], 9.2, 20),
         mtext(128, 154, '…… 再算一组，公式再写一遍 ……', 9, GRY),
         mtext(128, 196, '公式写了好几遍，改公式要改好几处', 10, RED, 700),
         mtext(128, 214, '温度换算在两种模式中都要用，也是这样', 9, '#4D4D4D')]
    x0 = 274
    o += [chip(x0, 6, 236, 24, '用函数：公式只写一遍，用时调用', fill=C, size=10, rx=4),
          frame(x0, 38, 236, 140, BG, C, 1, rx=4),
          code_lines(x0 + 12, 60, ['float parallel(float r1, float r2)', '{', '    return r1 * r2 / (r1 + r2);', '}'], 9.2, 16.5),
          code_lines(x0 + 12, 140, ['parallel(100, 100)  → 50.00', 'parallel(220, 330)  → 132.00'], 9.2, 17, C, 700),
          mtext(x0 + 118, 196, '每算一组，只要调用一次', 10, C, 700),
          mtext(x0 + 118, 214, '改公式只改函数中的一处', 9, '#4D4D4D'),
          arrow([(250, 108), (270, 108)], M, 1.6)]
    return svgwrap(W, H, ''.join(o))


figs['f_why'] = f_why()


# ================================================================== 图8-4 函数定义的四个组成部分
def f_defn():
    W, H = 520, 184
    size = 14
    cw = 0.602 * size
    L1 = 'float parallel(float r1, float r2)'
    code = [L1, '{', '    return r1 * r2 / (r1 + r2);', '}']
    x0, yb, lh = 100, 86, 19
    o = [f'<rect x="{x0 - 12}" y="68" width="{len(L1) * cw + 24:.1f}" height="86" rx="5" fill="{BG}"/>']
    for i, s in enumerate(code):
        o.append(f'<text x="{x0}" y="{yb + i * lh}" font-size="{size}" font-weight="{700 if i == 0 else 400}" fill="{D}" font-family="{MONO}" xml:space="preserve">{esc(s)}</text>')
    parts = [(0, 5, K1, '①函数类型', '返回值的类型', 70), (6, 14, K2, '②函数名', '见名知义', 190), (14, 34, K3, '③形式参数表', '每个形参都要写出类型', 330)]
    for c0, c1, col, t1, t2, lx in parts:
        a, b_ = x0 + c0 * cw, x0 + c1 * cw
        o.append(f'<path d="M{a + 1:.1f},66 v-6 H{b_ - 1:.1f} v6" fill="none" stroke="{col}" stroke-width="1.6"/>')
        o.append(seg([((a + b_) / 2, 60), (lx, 44)], col, 1.2, True))
        o.append(mtext(lx, 18, t1, 10, col, 700) + mtext(lx, 34, t2, 8.8, '#1F1F1F'))
    bx = x0 + len(L1) * cw + 18
    o.append(f'<path d="M{bx:.1f},94 q6,0 6,6 v14 q0,6 6,6 q-6,0 -6,6 v14 q0,6 -6,6" fill="none" stroke="{D}" stroke-width="1.6"/>')
    o.append(mtext(bx + 18, 112, '④函数体', 10, D, 700, 'start') + mtext(bx + 18, 128, '声明部分 + 执行部分', 8.4, '#1F1F1F', 400, 'start'))
    a, b_ = x0 + 4 * cw, x0 + 10 * cw
    o.append(seg([(a, yb + 2 * lh + 3), (b_, yb + 2 * lh + 3)], RED, 1.6))
    o.append(seg([((a + b_) / 2, yb + 2 * lh + 5), ((a + b_) / 2, 160)], RED, 1.1, True))
    o.append(mtext((a + b_) / 2 - 6, 170, 'return 语句：函数到此结束，把表达式的值带回调用处', 9, RED, 700, 'start'))
    return svgwrap(W, H, ''.join(o))


figs['f_defn'] = f_defn()


# ================================================================== 图8-5 函数调用的过程
def f_call():
    W, H = 520, 248
    o = [chip(10, 6, 220, 22, '主调函数 main', size=9.6, rx=4), chip(290, 6, 220, 22, '被调函数 parallel', size=9.6, rx=4),
         frame(10, 34, 220, 138, '#fff', L, 1, rx=4),
         code_lines(20, 54, ['int main(void)', '{', '    float r;', '', '    printf("%.2f Ω\\n", r);', '    return 0;', '}'], 9.2, 18),
         code_lines(20, 108, ['    r = parallel(220, 330);'], 9.2, 18, RED, 700),
         frame(290, 60, 220, 84, BG, C, 1, rx=4),
         code_lines(298, 80, ['float parallel(float r1, float r2)', '{', '', '}'], 9.2, 18),
         code_lines(298, 116, ['    return r1 * r2 / (r1 + r2);'], 9.2, 18, C, 700)]
    o.append(num(184, 105, 1, RED, 6.5, 8))
    o.append(rarrow([(192, 100), (288, 78)], 1.5) + num(238, 80, 2, RED, 6.5, 8))
    o.append(num(484, 113, 3, C, 6.5, 8))
    o.append(arrow([(288, 120), (192, 110)], C, 1.5) + num(238, 126, 4, C, 6.5, 8))
    steps = [(RED, '执行到调用处，main 暂停'), (RED, '把实参 220、330 依次传给形参 r1、r2，转去执行 parallel'),
             (C, '执行函数体，遇到 return，带着返回值 132.00 返回'), (C, '回到调用处，132.00 赋给 r，main 接着往下执行')]
    for k, (col, s) in enumerate(steps):
        y = 188 + k * 16
        o.append(num(18, y, k + 1, col, 6.5, 8) + mtext(30, y, s, 9, '#1F1F1F', 400, 'start'))
    return svgwrap(W, H, ''.join(o), REDMK)


figs['f_call'] = f_call()


# ================================================================== 图8-6 函数定义在前和在后的两种布局
def f_decl():
    W, H = 520, 240
    o = []

    def block(x, y, w, lines, col, fill='#fff', tag=None, hot=None):
        h = len(lines) * 14 + 10
        out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="{col}" stroke-width="1.2"/>'
        for i, s in enumerate(lines):
            red = hot is not None and i == hot
            out += code_lines(x + 8, y + 17 + i * 14, [s], 8.4, 14, RED if red else '#1F1F1F', 700 if red else 400)
        if tag:
            out += chip(x + w - 46, y + 4, 42, 16, tag, fill=col, size=8.4, rx=3)
        return out
    main = ['int main(void)', '{', '    … parallel(220, 330) …', '}']
    defn = ['float parallel(float r1, float r2)', '{ return r1 * r2 / (r1 + r2); }']
    xa, xb, w = 10, 270, 240
    o.append(mtext(xa, 12, '（a）定义写在调用之前', 9.8, D, 700, 'start') + mtext(xb, 12, '（b）先声明，定义写在调用之后', 9.8, D, 700, 'start'))
    o.append(block(xa, 26, w, ['#include <stdio.h>'], L))
    o.append(block(xa, 56, w, defn, K2, BG, '定义'))
    o.append(block(xa, 100, w, main, C, '#fff', None, 2))
    o.append(block(xb, 26, w, ['#include <stdio.h>'], L))
    o.append(block(xb, 56, w, ['float parallel(float r1, float r2);'], K3, '#fff', '声明'))
    o.append(block(xb, 86, w, main, C, '#fff', None, 2))
    o.append(block(xb, 158, w, defn, K2, BG, '定义'))
    o.append(rarrow([(416, 131), (488, 131), (488, 82)], 1.3, True) + mtext(482, 108, '先声明', 8.4, RED, 700, 'end') + mtext(482, 120, '后调用', 8.4, RED, 700, 'end'))
    o.append(mtext(xa + w / 2, 186, '读到调用时，已经读过定义：可以不写声明', 8.8, C, 700))
    o.append(mtext(xb + w / 2, 214, '定义在调用之后：调用之前要先声明', 8.8, C, 700))
    o.append(mtext(260, 232, '编译器从上往下读程序：读到函数调用时，必须已经知道这个函数的类型、名字和参数', 8.6, GRY))
    return svgwrap(W, H, ''.join(o), REDMK)


figs['f_decl'] = f_decl()


# ================================================================== 图8-7 参数传递：值传递
def f_pass():
    W, H = 520, 262
    o = [mtext(10, 12, '（a）t = to_temp(v);　实参 v 的值复制给形参 v，返回值赋给 t', 9.6, D, 700, 'start')]
    o.append(frame(20, 26, 170, 82) + chip(28, 32, 50, 16, 'main', size=8.6, rx=3))
    o.append(mtext(58, 66, 'v', 11, D, 700, mono=True) + cell(70, 55, 64, 22, '2.75', BG, C, '#1F1F1F', 10, mono=True))
    o.append(mtext(58, 92, 't', 11, D, 700, mono=True) + cell(70, 81, 64, 22, '64.00', BG, C, RED, 10, mono=True, weight=700))
    o.append(frame(330, 26, 170, 82, BG) + chip(338, 32, 60, 16, 'to_temp', size=8.6, rx=3))
    o.append(mtext(394, 66, 'v', 11, D, 700, mono=True) + cell(406, 55, 64, 22, '2.75', '#fff', C, '#1F1F1F', 10, mono=True))
    o.append(code_lines(346, 96, ['return 20 + v * 16;'], 9, 14))
    o.append(rarrow([(136, 66), (384, 66)], 1.5) + mtext(256, 58, '① 复制实参的值', 8.8, RED, 700))
    o.append(arrow([(330, 92), (137, 92)], C, 1.5) + mtext(260, 102, '② return 带回 64.00', 8.8, C, 700))
    o.append(mtext(260, 122, '实参 v 和形参 v 同名，却是两个不同的变量，各有各的存储单元；函数返回后，形参 v 被释放', 8.6, GRY))
    o.append(mtext(10, 144, '（b）swap(a, b);　交换的只是形参（复印件），实参（原件）不变', 9.6, D, 700, 'start'))
    stages = [('① 调用：复制实参的值', (3, 5), (3, 5), 'copy'), ('② swap 中交换形参', (3, 5), (5, 3), 'swap'), ('③ 返回后', (3, 5), None, 'back')]

    def vars_(x, y, name, ab, col, weight, fill):
        out = frame(x, y, 70, 70, fill) + chip(x + 4, y + 4, 40, 14, name, size=8, rx=3)
        for j, (nm, v) in enumerate(zip('ab', ab)):
            out += mtext(x + 14, y + 33 + j * 22, nm, 10, D, 700, mono=True) + cell(x + 24, y + 23 + j * 22, 38, 20, str(v), '#fff', C, col, 10, mono=True, weight=weight)
        return out
    for s, (title, ma, sa, kind) in enumerate(stages):
        sx = 14 + s * 172
        o.append(mtext(sx + 76, 164, title, 9, RED if kind == 'swap' else D, 700))
        o.append(vars_(sx, 174, 'main', ma, C if kind == 'back' else '#1F1F1F', 700 if kind == 'back' else 400, '#fff'))
        if sa:
            o.append(vars_(sx + 82, 174, 'swap', sa, RED if kind == 'swap' else '#1F1F1F', 700 if kind == 'swap' else 400, BG))
        else:
            o.append(frame(sx + 82, 174, 70, 70, '#fff', GRY, 1, True) + mtext(sx + 117, 209, '形参已释放', 8.4, GRY))
        if kind == 'copy':
            o.append(rarrow([(sx + 71, 209), (sx + 81, 209)], 1.3))
        if s < 2:
            o.append(arrow([(sx + 155, 209), (sx + 169, 209)], M, 1.6))
    o.append(mtext(260, 254, '形参只是实参的“复印件”：复印件怎么改，原件都不变', 8.6, GRY))
    return svgwrap(W, H, ''.join(o), REDMK)


figs['f_pass'] = f_pass()


# ================================================================== 图8-8 地址传递：形参数组与实参数组共用存储单元
def f_arrpass():
    W, H = 520, 172
    o = []
    x0, y0, w, h = 214, 52, 92, 46
    old, new = ['1.85', '2.80', '2.55'], ['1.80', '2.75', '2.50']
    o.append(mtext(x0 + 1.5 * w, 16, '同一段存储单元：3 个 float 型元素', 9.4, D, 700))
    for k in range(3):
        x = x0 + k * w
        o.append(mtext(x + w / 2, y0 - 10, f'v[{k}]', 9.4, D, 700, mono=True))
        o.append(f'<rect x="{x}" y="{y0}" width="{w}" height="{h}" fill="{BG}" stroke="{C}" stroke-width="1.2"/>')
        o.append(mtext(x + w / 2, y0 + 14, old[k], 9, GRY, 400, mono=True) + seg([(x + w / 2 - 16, y0 + 14), (x + w / 2 + 16, y0 + 14)], GRY, 1))
        o.append(mtext(x + w / 2, y0 + 33, new[k], 11, RED, 700, mono=True))
    o.append(chip(14, 34, 156, 24, '实参：main 中的数组 v', fill=C, size=9.2, rx=4))
    o.append(chip(14, 92, 156, 24, '形参：calibrate 中的 v', fill='#fff', color=C, stroke=C, size=9.2, rx=4))
    o.append(arrow([(170, 46), (212, 66)], C, 1.4) + arrow([(170, 104), (212, 84)], C, 1.4))
    o.append(mtext(192, 75, '首地址', 8, RED, 700))
    o.append(mtext(260, 124, '调用 calibrate(v, 3, 0.05) 时，传给形参 v 的是数组的首地址，两个名字指向同一段存储单元', 9, '#1F1F1F'))
    o.append(mtext(260, 142, '函数中的 v[i] = v[i] - d 改的就是主函数中的元素（灰色为调用前，红色为调用后）', 9, '#1F1F1F'))
    o.append(mtext(260, 160, '回到主函数，数组 v 中已经是校准后的电压', 9, C, 700))
    return svgwrap(W, H, ''.join(o))


figs['f_arrpass'] = f_arrpass()


# ================================================================== 图8-9 嵌套调用的执行过程
def f_nest():
    W, H = 520, 232
    o = []
    for cx, name in ((85, 'main 函数'), (260, 'comb 函数'), (435, 'fact 函数')):
        o.append(frame(cx - 70, 6, 140, 196, '#fff', L, 1, rx=6) + chip(cx - 50, 12, 100, 22, name, size=9.4, rx=4))

    def run_(x, y1, y2):
        return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{C}" stroke-width="2.6"/>'

    def wait(x, y1, y2):
        return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{M}" stroke-width="1.4" stroke-dasharray="4 3"/>'
    o.append(run_(85, 44, 70) + wait(85, 70, 170) + run_(85, 170, 192) + arrow([(85, 190), (85, 196)], C, 2))
    o.append(run_(260, 84, 102) + wait(260, 102, 146) + run_(260, 146, 160))
    o.append(run_(435, 116, 136) + mtext(443, 126, '求 n!', 8.4, '#4D4D4D', 400, 'start'))
    o.append(rarrow([(87, 70), (258, 84)], 1.4) + mtext(150, 64, '① 调用 comb(5, 2)', 8.6, RED, 700))
    o.append(rarrow([(262, 102), (433, 116)], 1.4) + mtext(346, 98, '② 调用 fact', 8.6, RED, 700))
    o.append(arrow([(433, 136), (262, 146)], C, 1.4) + mtext(346, 152, '③ 返回 n!', 8.6, C, 700))
    o.append(arrow([(258, 160), (87, 170)], C, 1.4) + mtext(166, 176, '④ 返回 10', 8.6, C, 700))
    o.append(mtext(93, 192, '⑤ 接着执行', 8.6, D, 700, 'start'))
    o.append(mtext(435, 160, '（comb 中共调用 3 次）', 8.4, GRY))
    o.append(mtext(260, 222, '粗实线：正在执行　　虚线：暂停，等待被调函数返回', 8.6, GRY))
    return svgwrap(W, H, ''.join(o), REDMK)


figs['f_nest'] = f_nest()


# ================================================================== 图8-10 递归调用 fact(4) 的递推和回归
def f_rec():
    W, H = 520, 206
    o = [mtext(20, 16, 'main 调用 fact(4)，最后得到 24', 9.4, D, 700, 'start'),
         mtext(510, 16, '红色：递推，一层层调用，直到递归出口', 8.8, RED, 700, 'end'),
         mtext(510, 32, '蓝色：回归，一层层返回，算出结果', 8.8, C, 700, 'end')]
    for i in range(4):
        n = 4 - i
        x, y = 20 + i * 120, 40 + i * 42
        last = n == 1
        o.append(f'<rect x="{x}" y="{y}" width="110" height="34" rx="4" fill="{"#fff" if last else BG}" stroke="{RED if last else C}" stroke-width="1.2"/>')
        o.append(mtext(x + 55, y + 11, f'fact({n})', 9.6, D, 700, mono=True))
        o.append(mtext(x + 55, y + 25, '= 1（递归出口）' if last else f'= {n} × fact({n - 1})', 8.8, RED if last else '#1F1F1F', 700 if last else 400))
        if i < 3:
            o.append(rarrow([(x + 28, y + 34), (x + 28, y + 59), (x + 118, y + 59)], 1.3))
            o.append(mtext(x + 34, y + 50, f'调用 fact({n - 1})', 8.4, RED, 400, 'start'))
            o.append(arrow([(x + 204, y + 42), (x + 204, y + 17), (x + 112, y + 17)], C, 1.3))
            o.append(mtext(x + 208, y + 32, f'返回 {[6, 2, 1][i]}', 8.6, C, 700, 'start'))
    o.append(mtext(20, 196, '每一层的形参 n、变量 f 都是各自独立的', 8.6, GRY, 400, 'start'))
    return svgwrap(W, H, ''.join(o), REDMK)


figs['f_rec'] = f_rec()


# ================================================================== 图8-11 汉诺塔（3 个盘子）
def f_hanoi():
    W, H = 520, 152
    DW = {3: 36, 2: 27, 1: 18}
    DF = {3: C, 2: M, 1: L}
    states = [('开始', '', {'A': [3, 2, 1], 'B': [], 'C': []}),
              ('① 上面 2 个：A → B', '借助 C', {'A': [3], 'B': [2, 1], 'C': []}),
              ('② 最大的 1 个：A → C', '', {'A': [], 'B': [2, 1], 'C': [3]}),
              ('③ 那 2 个：B → C', '借助 A', {'A': [], 'B': [], 'C': [3, 2, 1]})]
    o = []
    for k, (t1, t2, st) in enumerate(states):
        x0 = 4 + k * 129
        o.append(frame(x0, 4, 124, 118, '#fff', L, 1, rx=6))
        o.append(mtext(x0 + 62, 18, t1, 9, RED if k else D, 700) + (mtext(x0 + 62, 32, t2, 8.4, GRY) if t2 else ''))
        base = 98
        o.append(seg([(x0 + 6, base), (x0 + 118, base)], D, 2))
        for j, peg in enumerate('ABC'):
            px = x0 + 24 + j * 38
            o.append(seg([(px, base), (px, 46)], GRY, 2.4))
            o.append(mtext(px, 110, peg, 9, D, 700))
            for lv, d in enumerate(st[peg]):
                w = DW[d]
                o.append(f'<rect x="{px - w / 2}" y="{base - 9 * (lv + 1)}" width="{w}" height="8" rx="2" fill="{DF[d]}" stroke="{C}" stroke-width="0.8"/>')
    o.append(mtext(260, 140, 'n 个盘子：先把上面 n − 1 个移到中间的柱子，再移最大的一个，最后把 n − 1 个移到目标柱子', 8.8, '#1F1F1F'))
    return svgwrap(W, H, ''.join(o))


figs['f_hanoi'] = f_hanoi()


# ================================================================== 图8-12 任务三的函数调用关系
def f_modules():
    W, H = 520, 224
    o = []

    def node(x, y, w, h, name, job, fill=BG, stroke=C, dash=False):
        return (frame(x, y, w, h, fill, stroke, 1.3, dash)
                + mtext(x + w / 2, y + 12, name, 10, D, 700, mono=True) + mtext(x + w / 2, y + h - 10, job, 8.6, '#1F1F1F'))
    o.append(f'<rect x="190" y="6" width="140" height="38" rx="5" fill="{C}"/>' + mtext(260, 18, 'main', 10, '#fff', 700, mono=True) + mtext(260, 34, '输入、选择模式', 8.6, '#fff'))
    o.append(node(160, 88, 170, 38, 'check_probe', '处理一路探头'))
    o.append(node(380, 88, 120, 38, 'patrol', '递归巡检', '#fff', M, True))
    o.append(node(20, 160, 150, 38, 'to_temp', '电压换算为温度'))
    o.append(node(185, 160, 150, 38, 'is_high', '判断是否高温，输出结果'))
    o.append(node(350, 160, 150, 38, 'record', '输出告警记录'))
    o.append(arrow([(245, 44), (245, 86)], C, 1.4) + mtext(237, 65, '单点查询：调用 1 次\n循环巡检：调用 3 次', 8.4, '#1F1F1F', 400, 'end', 1.35))
    o.append(arrow([(318, 44), (420, 86)], M, 1.3, True) + mtext(382, 50, '递归巡检时', 8.4, GRY, 400, 'start'))
    o.append(f'<path d="M470,88 C470,64 516,66 502,100" fill="none" stroke="{M}" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#ar)"/>')
    o.append(mtext(514, 58, '调用自己', 8.4, GRY, 400, 'end'))
    o.append(arrow([(380, 107), (332, 107)], M, 1.3, True))
    o.append(arrow([(190, 126), (110, 158)], C, 1.3) + num(150, 142, 1, C, 7, 8.6))
    o.append(arrow([(245, 126), (260, 158)], C, 1.3) + num(252.5, 142, 2, C, 7, 8.6))
    o.append(arrow([(300, 126), (410, 158)], C, 1.3) + num(355, 142, 3, C, 7, 8.6) + mtext(366, 142, '高温时', 8.4, RED, 700, 'start'))
    o.append(mtext(260, 214, '①②③ 是 check_probe 中调用的先后顺序；虚线是递归版本（patrol_rec.c）增加的 patrol 函数', 8.4, GRY))
    return svgwrap(W, H, ''.join(o))


figs['f_modules'] = f_modules()


# ================================================================== 图8-13 递归巡检 3 路探头
def f_patrolrec():
    W, H = 520, 222
    o = [mtext(10, 14, 'main 调用 patrol(1, 3, limit)', 9.4, D, 700, 'start'),
         mtext(510, 14, '红色：递推，逐路处理　　蓝色：回归，一层层返回', 8.6, '#4D4D4D', 700, 'end')]
    for i in range(4):
        n = i + 1
        x, y = 10 + i * 118, 28 + i * 46
        last = n == 4
        o.append(f'<rect x="{x}" y="{y}" width="150" height="36" rx="4" fill="{"#fff" if last else BG}" stroke="{RED if last else C}" stroke-width="1.2"/>')
        o.append(mtext(x + 75, y + 12, f'patrol({n}, 3, limit)', 9, D, 700, mono=True))
        o.append(mtext(x + 75, y + 27, 'i > total：返回（递归出口）' if last else f'处理 {n} 号探头，再调用下一层', 8.4, RED if last else '#1F1F1F', 700 if last else 400))
        if i < 3:
            o.append(rarrow([(x + 24, y + 36), (x + 24, y + 64), (x + 116, y + 64)], 1.3))
            o.append(arrow([(x + 254, y + 46), (x + 254, y + 18), (x + 152, y + 18)], C, 1.3))
            o.append(mtext(x + 250, y + 32, '返回', 8.4, C, 700, 'end'))
    o.append(mtext(10, 212, '每一层的形参 i 和变量 v 都是各自独立的；第 4 层不再处理探头，开始一层层返回', 8.6, GRY, 400, 'start'))
    return svgwrap(W, H, ''.join(o), REDMK)


figs['f_patrolrec'] = f_patrolrec()


# ================================================================== 图8-14 全局变量与局部变量的作用范围
def f_scope():
    W, H = 520, 240
    code = [(5, 'int n = 10;'), (6, ''), (7, 'void show(void)'), (8, '{'), (9, '    printf("show 函数中：n = %d\\n", n);'), (10, '}'), (11, ''),
            (12, 'int main(void)'), (13, '{'), (14, '    int n = 5;'), (15, ''), (16, '    printf("main 函数中：n = %d\\n", n);'), (17, '    show();'),
            (18, '    return 0;'), (19, '}')]
    y0, lh = 22, 14.5
    o = []
    hl = {5: BG, 9: BG, 14: PINK, 16: PINK}
    for k, (ln, s) in enumerate(code):
        y = y0 + k * lh
        if ln in hl:
            o.append(f'<rect x="38" y="{y - 10.5:.1f}" width="216" height="14" fill="{hl[ln]}"/>')
        o.append(f'<text x="32" y="{y:.1f}" font-size="8" fill="{GRY}" text-anchor="end" font-family="{MONO}">{ln}</text>')
        o.append(f'<text x="42" y="{y:.1f}" font-size="9" fill="#1F1F1F" font-family="{MONO}" xml:space="preserve">{esc(s)}</text>')
    yl = lambda ln: y0 + (ln - 5) * lh
    gx, lx = 282, 266
    o.append(f'<path d="M{gx - 6},{yl(5) - 10} h6 V{yl(19) + 4} h-6" fill="none" stroke="{C}" stroke-width="1.8"/>')
    o.append(f'<path d="M{lx - 6},{yl(14) - 10} h6 V{yl(19) + 4} h-6" fill="none" stroke="{RED}" stroke-width="1.8"/>')
    tx = 294
    o.append(mtext(tx, 24, '全局变量 n（值为 10）', 9.4, C, 700, 'start'))
    o.append(mtext(tx, 41, '作用范围：从定义处到文件末尾', 8.6, '#1F1F1F', 400, 'start'))
    o.append(mtext(tx, 57, 'show 中没有定义 n，第 9 行用的', 8.6, '#1F1F1F', 400, 'start'))
    o.append(mtext(tx, 72, '是全局变量 n，输出 10', 8.6, '#1F1F1F', 400, 'start'))
    ym = (yl(14) + yl(19)) / 2
    o.append(seg([(lx + 2, ym), (tx - 4, ym)], RED, 1.1, True))
    o.append(mtext(tx, ym - 24, '局部变量 n（值为 5）', 9.4, RED, 700, 'start'))
    o.append(mtext(tx, ym - 7, '作用范围：从定义处到 main 结束', 8.6, '#1F1F1F', 400, 'start'))
    o.append(mtext(tx, ym + 9, '第 16 行用的是局部变量 n，输出 5', 8.6, '#1F1F1F', 400, 'start'))
    o.append(mtext(tx, ym + 25, '同名的全局变量 n 在这里被“屏蔽”', 8.6, RED, 700, 'start'))
    return svgwrap(W, H, ''.join(o))


figs['f_scope'] = f_scope()


# ================================================================== 图8-15 变量的存储方式和生存期
def f_storage():
    W, H = 520, 258
    o = [mtext(90, 14, '用户程序的存储空间', 9.4, D, 700),
         mtext(381, 14, '以 static_demo.c 为例：count 函数被调用 3 次', 9.4, D, 700)]
    o.append(cell(10, 26, 160, 40, '', '#fff', C) + mtext(90, 40, '程序区', 9.6, D, 700) + mtext(90, 56, '存放程序的代码', 8.4, GRY))
    o.append(cell(10, 66, 160, 74, '', BG, C) + mtext(90, 82, '静态存储区', 9.6, D, 700) + mtext(90, 103, '全局变量', 8.6) + mtext(90, 121, 'static 局部变量（如 b）', 8.6))
    o.append(cell(10, 140, 160, 74, '', '#fff', C) + mtext(90, 156, '动态存储区', 9.6, D, 700) + mtext(90, 177, '形参', 8.6) + mtext(90, 195, '自动局部变量（如 a）', 8.6))
    calls = [(292, 332), (362, 402), (432, 472)]
    for a, b_ in calls:                       # 对齐虚线只画在色条附近，不穿过说明文字
        for y1, y2 in ((84, 112), (156, 186), (208, 222)):
            o.append(seg([(a, y1), (a, y2)], L, 1, True) + seg([(b_, y1), (b_, y2)], L, 1, True))
    # 静态局部变量 b：程序运行期间一直存在
    o.append(mtext(214, 99, 'b', 13, D, 700, mono=True) + mtext(214, 115, '静态', 8.4, D, 700))
    o.append(f'<rect x="256" y="96" width="250" height="12" fill="{C}"/>')
    for k, (a, b_) in enumerate(calls):
        o.append(mtext(b_, 88, f'b={k + 1}', 8.4, D, 700))
    o.append(mtext(256, 124, '程序开始时“出生”一次，值一直保留到程序结束', 8.4, '#1F1F1F', 400, 'start'))
    # 自动变量 a：每次调用时存在
    o.append(mtext(214, 173, 'a', 13, M, 700, mono=True) + mtext(214, 189, '自动', 8.4, M, 700))
    for a, b_ in calls:
        o.append(f'<rect x="{a}" y="170" width="{b_ - a}" height="12" fill="{M}"/>' + mtext((a + b_) / 2, 162, 'a=1', 8.4, M, 700))
    o.append(mtext(256, 198, '每次调用都重新“出生”，函数返回就“消失”', 8.4, '#1F1F1F', 400, 'start'))
    o.append(arrow([(256, 222), (510, 222)], GRY, 1.2))
    o.append(mtext(256, 250, '程序开始', 8.4, GRY, 400, 'start') + mtext(506, 250, '程序结束', 8.4, GRY, 400, 'end'))
    for k, (a, b_) in enumerate(calls):
        o.append(mtext((a + b_) / 2, 236, f'第 {k + 1} 次调用', 8.4, D, 700))
    return svgwrap(W, H, ''.join(o))


figs['f_storage'] = f_storage()


# ================================================================== 图8-16 AI 升华：四格漫画
def f_comic():
    W, H = 520, 330
    o = []
    PW, PH = 254, 158
    pos = [(4, 4), (262, 4), (4, 168), (262, 168)]
    for k, (x, y) in enumerate(pos, 1):
        o.append(f'<rect x="{x}" y="{y}" width="{PW}" height="{PH}" rx="8" fill="#fff" stroke="{C}" stroke-width="1.3"/>')
        o.append(f'<circle cx="{x + 14}" cy="{y + 14}" r="9" fill="{C}"/>' + mtext(x + 14, y + 14, str(k), 10, '#fff', 700))
    # 1 AI 给出的函数
    x, y = 4, 4
    o.append(f'<rect x="{x + 12}" y="{y + 30}" width="136" height="116" rx="4" fill="#0C0C0C"/>')
    for j, s in enumerate(['int is_high(float t)', '{', '    if (t > 60)', '        return 1;', '    return 0;', '}']):
        o.append(f'<text x="{x + 20}" y="{y + 48 + j * 17}" font-size="8.6" fill="#CCCCCC" font-family="{MONO}" xml:space="preserve">{esc(s)}</text>')
    o.append(av_he(x + 206, y + 124, 22, 'happy'))
    o.append(bubble(x + 156, y + 28, 90, 46, 'AI 写好了\n判断高温的函数！', (x + 200, y + 100), 8.8))
    # 2 阈值传不进去
    x, y = 262, 4
    o.append(img('teacher', x + 14, y + 28, 30))
    o.append(bubble(x + 54, y + 26, 112, 40, 'C老师：阈值改成\n55 ℃，传进去！', (x + 46, y + 44), 8.6))
    o.append(f'<rect x="{x + 14}" y="{y + 78}" width="140" height="22" rx="3" fill="#0C0C0C"/>')
    o.append(f'<text x="{x + 22}" y="{y + 93}" font-size="9" fill="#CCCCCC" font-family="{MONO}" xml:space="preserve">is_high(t, limit)</text>')
    o.append(mtext(x + 14, y + 116, 'error: too many arguments', 8.4, RED, 700, 'start', mono=True))
    o.append(mtext(x + 14, y + 132, '（调用时实参太多）', 8.4, RED, 700, 'start'))
    o.append(av_he(x + 212, y + 126, 22, 'shock'))
    o.append(bubble(x + 168, y + 66, 78, 26, '编译出错了！', (x + 208, y + 100), 8.8))
    # 3 问题在哪里
    x, y = 4, 168
    o.append(f'<rect x="{x + 12}" y="{y + 30}" width="150" height="44" rx="4" fill="#0C0C0C"/>')
    o.append(code_lines(x + 20, y + 48, ['    if (t > 60)', '        return 1;'], 9, 17, '#CCCCCC'))
    gx = x + 20 + 12 * 0.602 * 9
    o.append(f'<ellipse cx="{gx + 5.4:.1f}" cy="{y + 45}" rx="11" ry="8" fill="none" stroke="{RED}" stroke-width="1.6"/>')
    o.append(mtext(x + 14, y + 96, '① 60 写死在函数里，阈值传不进去', 8.8, RED, 700, 'start'))
    o.append(mtext(x + 14, y + 116, '② 等于 60 算不算高温？没有说清', 8.8, RED, 700, 'start'))
    o.append(mtext(x + 14, y + 138, '问题出在第一次提问上！', 9, C, 700, 'start'))
    o.append(av_zhi(x + 214, y + 62, 18, 'think'))
    # 4 重新提问、测试
    x, y = 262, 168
    o.append(av_he(x + 40, y + 126, 22, 'think'))
    o.append(bubble(x + 12, y + 26, 132, 62, '重新提问时说清：\n阈值作为参数传入，\n等于阈值算正常', (x + 42, y + 102), 8.6))
    o.append(av_zhi(x + 206, y + 126, 22, 'happy'))
    o.append(bubble(x + 152, y + 38, 94, 44, 'AI 的回答，\n用边界值测一测！', (x + 204, y + 102), 8.6))
    o.append(img('magnifying_glass_tilted_left', x + 106, y + 104, 30))
    return svgwrap(W, H, ''.join(o), REDMK)


figs['f_comic'] = f_comic()

# ------------------------------------------------------------------ 课堂练习图标（与项目三～七相同）
figs['ico_practice'] = f'''<svg viewBox="0 0 54 54" width="54" height="54"><rect x="1" y="1" width="52" height="52" rx="10" fill="{C}"/>
<path d="M16 38l3-9 15-15 6 6-15 15z" fill="#fff"/><path d="M16 38l3-9 6 6z" fill="{L}"/><path d="M31 17l6 6" stroke="{C}" stroke-width="2"/></svg>'''

CSS = f'''
body {{ margin:0; background:#fff; font-family:{FONT}; }}
.fig {{ display:inline-block; padding:6px; background:#fff; margin:10px; }}
'''

if __name__ == '__main__':
    import os
    os.makedirs('fig', exist_ok=True)
    with open('fig/figs.html', 'w', encoding='utf8') as fh:
        fh.write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body>')
        for k, v in figs.items():
            fh.write(f'<div class="fig" id="{k}">{v}</div>\n')
    print(' '.join(figs))
