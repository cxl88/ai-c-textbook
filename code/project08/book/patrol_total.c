/* 程序名：patrol_total.c
   功能：用全局变量统计告警总数（任务四 技能训练 2） */
#include <stdio.h>

int alarm_total = 0;                   // 全局变量：告警总数

float to_temp(float v);                         // 电压换算为温度
int is_high(int n, float t, float limit);       // 判断是否高温
void record(int n, float v, float t);           // 记录告警
void check_probe(int n, float v, float limit);  // 处理一路探头

int main(void)
{
    int mode, n, i;                    // 模式、探头编号、循环变量
    float v, limit;                    // 电压、告警阈值

    printf("请输入告警阈值（℃）：");
    scanf("%f", &limit);
    printf("请选择模式（1 单点查询，2 批量巡检）：");
    scanf("%d", &mode);
    if (mode == 1)
    {
        printf("请输入探头编号和电压：");
        scanf("%d%f", &n, &v);
        check_probe(n, v, limit);      // 单点查询：调用一次
    }
    else if (mode == 2)
    {
        for (i = 1; i <= 3; i++)       // 批量巡检：循环调用 3 次
        {
            printf("请输入%d号探头的电压：", i);
            scanf("%f", &v);
            check_probe(i, v, limit);
        }
        printf("本次巡检共%d条告警\n", alarm_total);
    }
    else
    {
        printf("没有这种模式！\n");
    }
    return 0;
}

void check_probe(int n, float v, float limit)  // 处理一路探头
{
    float t;                                   // 局部变量

    if (v < 0 || v > 5)                // 电压超出 0～5 V：提示后返回
    {
        printf("%d号探头：电压%.2f V超出范围，请重测\n", n, v);
        return;
    }
    t = to_temp(v);
    if (is_high(n, t, limit))
    {
        record(n, v, t);
    }
}

float to_temp(float v)                 // 换算函数：电压换算为温度
{
    return 20 + v * 16;
}

int is_high(int n, float t, float limit)  // 高温返回 1，正常返回 0
{
    if (t > limit)
    {
        printf("%d号探头：%.2f ℃，高温告警！\n", n, t);
        return 1;
    }
    else
    {
        printf("%d号探头：%.2f ℃，正常\n", n, t);
        return 0;
    }
}

void record(int n, float v, float t)   // 记录函数：给告警编号
{
    static int no = 0;                 // 静态局部变量：告警序号

    no++;
    alarm_total++;                     // record 和 main 都要用
    printf("告警%d：%d号探头，电压%.2f V，", no, n, v);
    printf("温度%.2f ℃\n", t);
}
